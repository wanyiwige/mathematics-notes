"""Independent residual, Jacobian, parameter and numerical checks for chapter 6."""
from pathlib import Path
import json
import sympy as S
import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]
checks = []


def ck(name, expr):
    if isinstance(expr, S.MatrixBase):
        expr = list(expr)
    else:
        expr = [expr]
    residual = [S.simplify(S.trigsimp(e)) for e in expr]
    assert all(e == 0 for e in residual), (name, residual)
    checks.append(name)


x, y, u, v, t = S.symbols('x y u v t', real=True)
mu, b = S.symbols('mu b', positive=True)
p = S.symbols('p', integer=True, positive=True)
for q in [2, 3, 4]:
    F = S.Matrix([1-mu*x-x**p*y**q, b*(x**p*y**(q-1)-y)])
    ck(f'6.2.3 equilibrium q={q}', F.subs({x:1/mu, y:0}))
    target = S.diag(-mu, b*(mu**(-p)-1) if q == 2 else -b)
    ck(f'6.2.3 Jacobian q={q}', F.jacobian([x,y]).subs({x:1/mu, y:0})-target)
    ck(f'6.2.3 translation q={q}', F.subs({x:u+1/mu,y:v})-S.Matrix([
        -mu*u-(u+1/mu)**p*v**q, b*((u+1/mu)**p*v**(q-1)-v)]))

a, be, ga, de, ep = S.symbols('alpha beta gamma delta epsilon', positive=True)
F = S.Matrix([-a*x+be*x*x-ga*x*y, -de*y+ep*x*y])
J = F.jacobian([x,y])
xs, ys = de/ep, (be*de-a*ep)/(ga*ep)
for label, point in [('E0',{x:0,y:0}), ('E1',{x:a/be,y:0}), ('E*',{x:xs,y:ys})]:
    ck('6.2.6 equilibrium '+label, F.subs(point))
ck('6.2.6 J E0', J.subs({x:0,y:0})-S.diag(-a,-de))
ck('6.2.6 J E1', J.subs({x:a/be,y:0})-S.Matrix([[a,-ga*a/be],[0,ep*a/be-de]]))
Js = J.subs({x:xs,y:ys})
ck('6.2.6 trace interior', S.trace(Js)-be*xs)
ck('6.2.6 determinant interior', Js.det()-ga*ep*xs*ys)

c1,c2 = S.symbols('C1 C2', real=True)
z = S.Matrix([-1+S.exp(-t)*(c1*S.cos(S.sqrt(2)*t)+c2*S.sin(S.sqrt(2)*t)),
              1+S.sqrt(2)*S.exp(-t)*(-c1*S.sin(S.sqrt(2)*t)+c2*S.cos(S.sqrt(2)*t))])
ck('6.4.1(1) full solution residual', z.diff(t)-S.Matrix([-z[0]+z[1]-2,-2*z[0]-z[1]-1]))
U,V=S.symbols('U V',real=True)
ck('6.4.1(1) radial energy derivative', 2*U*(-U+S.sqrt(2)*V)+2*V*(-S.sqrt(2)*U-V)+2*(U*U+V*V))
ck('6.4.1(1) angular numerator', U*(-S.sqrt(2)*U-V)-V*(-U+S.sqrt(2)*V)+S.sqrt(2)*(U*U+V*V))
z = S.Matrix([1+c1*S.exp(t)+c2*S.exp(10*t),-2*c1*S.exp(t)+c2*S.exp(10*t)])
ck('6.4.1(3) full solution residual', z.diff(t)-S.Matrix([7*z[0]+3*z[1]-7,6*z[0]+4*z[1]-6]))
ck('6.4.1(3) characteristic vectors', S.Matrix([[7,3],[6,4]])*S.Matrix([[1,1],[-2,1]])-S.Matrix([[1,1],[-2,1]])*S.diag(1,10))

aa,bb,gg = S.symbols('aa bb gg', real=True)
A=S.Matrix([[aa,bb],[0,gg]])
P=S.Matrix([[1,bb/(gg-aa)],[0,1]])
ck('6.4.2 distinct-root similarity', A*P-P*S.diag(aa,gg))
z=S.Matrix([c1*S.exp(aa*t)+bb/(gg-aa)*c2*S.exp(gg*t),c2*S.exp(gg*t)])
ck('6.4.2 distinct-root solution residual', z.diff(t)-A*z)
z=S.Matrix([S.exp(aa*t)*(c1+bb*c2*t),c2*S.exp(aa*t)])
ck('6.4.2 repeated-root solution residual', z.diff(t)-S.Matrix([[aa,bb],[0,aa]])*z)
lam=S.symbols('lambda')
F=S.Matrix([-x+S.exp(-y)-1,1-S.exp(x+y)])
ck('6.4.4(2) equilibrium', F.subs({x:0,y:0}))
ck('6.4.4(2) Jacobian', F.jacobian([x,y]).subs({x:0,y:0})-S.Matrix([[-1,-1],[-1,-1]]))
ck('6.4.4(2) characteristic polynomial', F.jacobian([x,y]).subs({x:0,y:0}).charpoly(lam).as_expr()-lam*(lam+2))

# Algebraic checks for changed pre-chapter-4 calculations.
f=S.Function('f')(x)
vv=S.diff(f,x)-f/2
ck('2.4.3(7) first-order factorization', S.diff(vv,x)+vv/2-(S.diff(f,x,2)-f/4))
z=S.Function('z')(x)
ck('2.4.6 half-angle equation', (1+z*z)/2 * 2*z/(1+z*z)-z)

# Critical 6.2.3 case: finite-time numerical checks supplement the analytic proof.
# They do not establish the t -> infinity limit.
critical_runs=[]
for power in [1,2,5]:
    for bv in [.5,2.]:
        for x0 in [.96,1.04]:
            for y0 in [-.04,.04]:
                def field(tt,z):
                    xx,yy=z
                    return [1-xx-xx**power*yy*yy,bv*(xx**power-1)*yy]
                sol=solve_ivp(field,(0,100),[x0,y0],rtol=1e-9,atol=1e-11,max_step=.25)
                assert sol.success
                assert max(abs(sol.y[0]-1)) < .1
                assert max(abs(sol.y[1])) < .1
                assert abs(sol.y[0,-1]-1) < abs(x0-1)
                assert abs(sol.y[1,-1]) < abs(y0)
                critical_runs.append({'p':power,'b':bv,'initial':[x0,y0],'at_t100':sol.y[:,-1].tolist()})

report={'symbolic_passed':len(checks),'symbolic_checks':checks,
        'critical_case_numerical_runs':critical_runs,
        'proof_review':{
            '6.2.2':'ordering + known stability + squeeze; no uniform-in-t0 claim',
            '6.2.3 critical':'rectangle invariance; finite crossing; monotone |y|; exclude positive limit; scalar convolution',
            '6.2.4':'bounded columns give bounded semigroup for nonnegative time; Gronwall with integrable coefficient',
            '6.2.6 equality':'positive root and explicit invariant-boundary instability; no inference from zero eigenvalue',
            '6.4.2':'six distinct-root and six repeated-root panels cover all nonzero alpha,gamma',
            '6.4.4(2)':'unique zero via exp(x)-1-x; nonhyperbolic; no linear stability classification'}}
(ROOT/'qa/chapter6-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(checks)} symbolic identities; {len(critical_runs)} critical-case numerical runs passed.')
