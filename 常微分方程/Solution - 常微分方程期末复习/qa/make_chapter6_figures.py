"""Generate native TikZ phase portraits; positive rescaling preserves time arrows."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]


def portrait(matrix, center=(0., 0.), labels=('x', 'y'), special=()):
    a = np.asarray(matrix, dtype=float)
    cx, cy = center
    lines = [r'\begin{tikzpicture}[scale=.78,>=stealth]',
             r'\begin{scope}', r'\clip (-2.15,-2.15) rectangle (2.15,2.15);']
    for x in np.linspace(-1.8, 1.8, 5):
        for y in np.linspace(-1.8, 1.8, 5):
            z = np.array([x, y]); v = a @ z; norm = np.linalg.norm(v)
            if norm < 1e-9:
                continue
            v *= .16 / norm
            lines.append(fr'\draw[->,gray!50,thin] ({x:.4f},{y:.4f}) -- ({x+v[0]:.4f},{y+v[1]:.4f});')
    for v in special:
        v = np.array(v, float); v *= 3 / np.linalg.norm(v)
        lines.append(fr'\draw[dashed,orange!80!black] ({-v[0]:.4f},{-v[1]:.4f}) -- ({v[0]:.4f},{v[1]:.4f});')
    # Normalized field only changes speed by a positive scalar.
    def field(t, z):
        f = a @ z
        return f / max(np.linalg.norm(f), 1e-8)
    def boundary(t, z):
        return 2.1 - max(abs(z[0]), abs(z[1]))
    def near_origin(t, z):
        return np.linalg.norm(z) - .018
    boundary.terminal = near_origin.terminal = True
    for theta in np.linspace(.17, 2*np.pi+.17, 10, endpoint=False):
        z0 = .85 * np.array([np.cos(theta), np.sin(theta)])
        parts = []
        for sign in [-1, 1]:
            sol = solve_ivp(field, (0, sign*12), z0, events=(boundary, near_origin),
                            max_step=.09, rtol=1e-8, atol=1e-10)
            points = sol.y.T
            if sign == -1:
                points = points[::-1]
            parts.append(points)
        points = np.concatenate((parts[0][:-1], parts[1]))
        coords = ' '.join(f'({x:.4f},{y:.4f})' for x, y in points)
        lines.append(r'\draw[blue!65!black,thin] plot coordinates {'+coords+'};')
        # Add an arrow along the trajectory in increasing physical time.
        j = len(parts[0])-1
        if j+2 < len(points):
            x,y=points[j]; xx,yy=points[j+2]
            lines.append(fr'\draw[->,blue!65!black] ({x:.4f},{y:.4f}) -- ({xx:.4f},{yy:.4f});')
    lines += [r'\end{scope}',
              fr'\draw[->] (-2.15,{-cy:.4f}) -- (2.2,{-cy:.4f}) node[right] {{${labels[0]}$}};' if abs(cy)<2 else '',
              fr'\draw[->] ({-cx:.4f},-2.15) -- ({-cx:.4f},2.2) node[above] {{${labels[1]}$}};' if abs(cx)<2 else '',
              r'\fill (0,0) circle (1.6pt);',
              fr'\node[below right,font=\scriptsize,fill=white,inner sep=1pt] at (0,0) {{$({cx:g},{cy:g})$}};',
              r'\end{tikzpicture}']
    return '\n'.join(lines)


def single(name, matrix, center, caption, special=()):
    text = r'\begin{center}'+'\n'+portrait(matrix,center,special=special)+'\n'+r'\par\small '+caption+'\n'+r'\end{center}'+'\n'
    (ROOT/name).write_text(text, encoding='utf-8')


def panels(name, heading, entries, labels):
    text = ['\\clearpage', r'\noindent\textbf{'+heading+'}', r'\begin{center}']
    for i, (a,b,c,title,special) in enumerate(entries):
        text += [r'\begin{minipage}[t]{.47\linewidth}\centering',
                 r'{\small $\alpha='+str(a)+r',\ \gamma='+str(c)+r',\ \beta='+str(b)+r'$\par '+title+r'\par}',
                 portrait([[a,b],[0,c]], labels=labels, special=special), r'\end{minipage}']
        if i%2 == 0:
            text += [r'\hfill']
        elif i != len(entries)-1:
            text += [r'\par\vspace{.5em}']
    text += [r'\end{center}']
    (ROOT/name).write_text('\n'.join(text)+'\n', encoding='utf-8')


single('phase-6411.tex', [[-1,1],[-2,-1]], (-1,1),
       '习题6.4.1(1)：箭头随时间指向 $(-1,1)$，旋转方向为顺时针。')
single('phase-6413.tex', [[7,3],[6,4]], (1,0),
       '习题6.4.1(3)：虚线为两条特征直线，箭头随时间背离 $(1,0)$。', [(1,-2),(1,1)])
panels('phase-642-distinct.tex', '习题6.4.2：异根相图（变换后的 $(u,v)$ 坐标）', [
    (1,0,2,'不稳定结点：$0<\\alpha<\\gamma$', [(1,0),(0,1)]),
    (2,0,1,'不稳定结点：$0<\\gamma<\\alpha$', [(1,0),(0,1)]),
    (-1,0,-2,'稳定结点：$\\gamma<\\alpha<0$', [(1,0),(0,1)]),
    (-2,0,-1,'稳定结点：$\\alpha<\\gamma<0$', [(1,0),(0,1)]),
    (1,0,-1,'鞍点：横向离开，纵向进入', [(1,0),(0,1)]),
    (-1,0,1,'鞍点：横向进入，纵向离开', [(1,0),(0,1)])], ('u','v'))
panels('phase-642-repeated.tex', '习题6.4.2：重根相图（原 $(x,y)$ 坐标）', [
    (-1,0,-1,'渐近稳定星形结点', []),
    (1,0,1,'不稳定星形结点', []),
    (-1,1,-1,'渐近稳定退化结点：$\\beta>0$', [(1,0)]),
    (-1,-1,-1,'渐近稳定退化结点：$\\beta<0$', [(1,0)]),
    (1,1,1,'不稳定退化结点：$\\beta>0$', [(1,0)]),
    (1,-1,1,'不稳定退化结点：$\\beta<0$', [(1,0)])], ('x','y'))
print('Generated 14 phase portrait panels as four native TikZ inputs.')
