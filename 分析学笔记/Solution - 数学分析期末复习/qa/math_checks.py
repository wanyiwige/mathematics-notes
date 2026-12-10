"""Independent symbolic differentiation and numerical quadrature spot checks."""
from pathlib import Path
import json
import sympy as s
import mpmath as m
m.mp.dps=40
results=[]
def check(name,a,b,tol=m.mpf('1e-26')):
    err=abs(a-b); assert err<tol,(name,str(a),str(b),str(err))
    results.append({'check':name,'absolute_error':str(err)})
x,y=s.symbols('x y',real=True)
def symbolic(name,a,b):
    err=s.simplify(a-b); assert err==0,(name,err)
    results.append({'check':name,'symbolic_difference':'0'})
f=x*s.sin(x+y)+y*s.cos(x+y)
symbolic('12.1.16(2) xx',s.diff(f,x,2),(2-y)*s.cos(x+y)-x*s.sin(x+y))
symbolic('12.1.16(2) xy',s.diff(f,x,y),(1-y)*s.cos(x+y)-(x+1)*s.sin(x+y))
symbolic('12.1.16(2) yy',s.diff(f,y,2),-y*s.cos(x+y)-(x+2)*s.sin(x+y))
f=x*s.exp(x*y)
symbolic('12.1.16(3) xxy',s.diff(f,x,2,y),s.exp(x*y)*(2+4*x*y+x*x*y*y))
symbolic('12.1.16(3) xyy',s.diff(f,x,y,2),s.exp(x*y)*(3*x*x+x**3*y))
u=-y/(x*x-y*y)
symbolic('12.4.5(2) xx',s.diff(u,x,2),-2*y*(3*x*x+y*y)/(x*x-y*y)**3)
symbolic('12.4.5(2) xy',s.diff(u,x,y),2*x*(x*x+3*y*y)/(x*x-y*y)**3)
check('13.2.6(1)',m.quad(lambda x:x*2*(2*x)**m.mpf('1.5')/3,[0,m.mpf('.5')]),m.mpf(1)/21)
check('13.2.6(2)',m.quad(lambda x:(1-m.sqrt(2*x-x*x))/m.sqrt(2-x),[0,1]),2*m.sqrt(2)-m.mpf(8)/3)
check('13.2.6(11)',m.pi*(m.quad(lambda z:z*z*(2*z-z*z),[0,.5])+m.quad(lambda z:z*z*(1-z*z),[.5,1])),59*m.pi/480)
check('13.3.4(6)',m.quad(lambda t:-2*t+2*m.sin(t)*m.cos(t),[-m.pi/4,0]),m.pi**2/16-m.mpf('.5'))
check('13.3.5(5)',m.pi/2*(m.quad(lambda z:4*z*z,[0,1])+m.quad(lambda z:(3-z*z)**2,[1,m.sqrt(3)])),4*m.pi*(9*m.sqrt(3)-11)/15)
check('14.1.3(5)',2*m.quad(lambda t:((1+m.sin(2*t))**m.mpf('1.5')-1)/3,[0,m.pi/2]),(20-3*m.pi)/9)
check('14.1.4(6)',2*m.pi*m.quad(lambda r:r**3*m.sqrt(1+r*r),[0,4]),4*m.pi*(391*m.sqrt(17)+1)/15)
check('15.3.1(2)',m.quad(lambda t:1/m.sqrt(3-m.cos(t)),[0,m.pi]),m.gamma(m.mpf('.25'))**2/(4*m.sqrt(m.pi)))
check('15.3.1(6)',m.quad(lambda t:m.sin(t)**7*m.sqrt(m.cos(t)),[0,m.pi/2]),m.mpf(256)/1155)
for n in range(1,7):
    pi=m.pi
    check(f'16.1.3(1) b{n}',2/pi*m.quad(lambda t:(pi+t)*m.sin(n*t),[0,pi]),2*(1-2*(-1)**n)/m.mpf(n))
    check(f'16.1.3(2) b{n}',2/pi*m.quad(lambda t:m.exp(-2*t)*m.sin(n*t),[0,pi]),2*n*(1-(-1)**n*m.exp(-2*pi))/(pi*(n*n+4)))
    check(f'16.1.3(3) b{n}',2/pi*(m.quad(lambda t:2*t*m.sin(n*t),[0,pi/2])+m.quad(lambda t:pi*m.sin(n*t),[pi/2,pi])),4*m.sin(n*pi/2)/(pi*n*n)-2*(-1)**n/m.mpf(n))
    h=lambda k: (1-m.cos(k*pi/2))/k if k else m.mpf(0)
    check(f'16.1.3(4) b{n}',m.quad(lambda t:m.cos(pi*t/2)*m.sin(n*pi*t/2),[0,1]),(h(n+1)+h(n-1))/pi)
    J=(h(1+n)+h(1-n))/2
    check(f'16.1.4(3) a{n}',4/pi*(m.quad(lambda t:m.sin(2*t)*m.cos(2*n*t),[0,pi/4])+m.quad(lambda t:m.cos(2*n*t),[pi/4,pi/2])),2/pi*(J-m.sin(n*pi/2)/n))
    check(f'16.1.4(4) a{n}',2/pi*m.quad(lambda t:(2*t-pi)*m.cos(n*t),[pi/2,pi]),4*((-1)**n-m.cos(n*pi/2))/(pi*n*n))
    check(f'16.1.6(4) a{n}',m.quad(lambda t:m.exp(3*t)*m.cos(n*pi*t),[-1,0]),3*(1-(-1)**n*m.exp(-3))/(9+n*n*pi*pi))
    check(f'16.1.6(4) b{n}',m.quad(lambda t:m.exp(3*t)*m.sin(n*pi*t),[-1,0]),-n*pi*(1-(-1)**n*m.exp(-3))/(9+n*n*pi*pi))
    a=m.mpf('.7')
    check(f'16.2.9(2) a{n}',m.quad(lambda t:m.cos(a*t)*m.cos(n*t),[0,2*pi])/pi,a*m.sin(2*pi*a)/(pi*(a*a-n*n)))
    check(f'16.2.9(2) b{n}',m.quad(lambda t:m.cos(a*t)*m.sin(n*t),[0,2*pi])/pi,n*(m.cos(2*pi*a)-1)/(pi*(a*a-n*n)))
for R in (m.mpf('.5'),m.mpf(1),m.mpf(2)):
    def literal(t):
        x=R*m.cos(t); y=R*m.sin(t); dx=-y; dy=x
        return m.exp(x)*((x*m.sin(y)-y*m.cos(y))*dx+(x*m.cos(y)-y*m.sin(y))*dy)/(R*R)
    check(f'14.3.1(9) literal R={R}',m.quad(literal,[0,m.pi,2*m.pi]),2*m.pi-m.pi*R*R/2)
OUT=Path(__file__).resolve().parent
(OUT/'verification.json').write_text(json.dumps({'count':len(results),'checks':results},ensure_ascii=False,indent=2),encoding='utf-8')
print('Passed',len(results),'symbolic/numerical checks.')
