"""添加第七章及通用合订入口，保留现有前四章与用户正文。"""
from pathlib import Path
import re,json,hashlib
from textbook_chapter7 import QUESTIONS
from chapter7_solutions import DATA
OUT=Path(__file__).resolve().parent
ROOT=OUT.parent
NOTES=ROOT/'chapters'/'Part 2'/'chapter5.tex'
MAIN='抽象代数习题详解.tex'
QA=OUT/'qa'/'原教材第七章'
QA.mkdir(parents=True,exist_ok=True)
protected=[ROOT/'main.tex',ROOT/'main.pdf',NOTES]+[OUT/f'chapter{i}.tex' for i in range(1,5)]
protected+=[OUT/'抽象代数前四章全部习题详解.tex',OUT/'抽象代数前四章全部习题详解.pdf']
before={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in protected}
snapshot=QA/'开始时原文件哈希.json'
if not snapshot.exists():snapshot.write_text(json.dumps(before,ensure_ascii=False,indent=2),encoding='utf-8')
lines=NOTES.read_text(encoding='utf-8-sig').splitlines()
def find(s):return next(i for i,l in enumerate(lines,1) if s in l)
specs={
 'c7generated':(r'\section{单扩张}','生成子域、子环与复合生成的性质'),
 'c7simple':(r'\label{p2:field-simple}','代数单扩张与超越单扩张的表示'),
 'c7minimal':(r'\begin{definition}', '极小多项式与代数元的定义'),
 'c7finite':(r'\label{p2:finite-algebraic}','有限扩张必为代数扩张'),
 'c7simpledeg':(r'\label{p2:simple-degree}','单扩张次数与幂基'),
 'c7tower':(r'\label{p2:tower-degree}','次数乘法公式及乘积基证明'),
 'c7algtrans':(r'\label{p2:algebraic-transitivity}','代数扩张的传递性'),
 'c7splitting':(r'\label{p2:splitting-existence}','分裂域的定义、存在性及由根生成'),
 'c7rootiso':(r'\label{p2:root-isomorphism-extension}','单根扩张之间的同构延拓'),
 'c7splitiso':(r'\label{p2:splitting-isomorphism}','分裂域的同构延拓定理'),
 'c7normal':(r'\label{p2:finite-normal-splitting}','正规扩张的定义与有限正规扩张的分裂域判据'),
 'c7multiplicity':(r'\label{p2:root-multiplicity-derivative}','重根与形式导数'),
 'c7derivative':(r'\label{p2:irreducible-derivative}','不可约多项式的导数与可分性'),
 'c7inseparable':(r'\label{p2:inseparable-root-form}','不可分多项式的形式及共同根重数'),
 'c7pth':(r'\label{p2:p-th-root-irreducible}','纯不可分二项式的不可约性'),
 'c7septower':(r'\label{p2:separable-tower}','可分扩张塔式定理及可分元组成子域'),
 'c7pure':('称为\\textbf{纯不可分扩张}','纯不可分扩张与可分闭包的定义'),
 'c7finitefield':(r'\label{p2:finite-field-classification}','有限域分类、元素计数与乘法群循环性'),
 'c7frobenius':(r'\label{p2:frobenius-finite}','有限域弗罗贝尼乌斯自同构'),
 'c7cyclotomic':(r'\section{分圆域}','分圆多项式、默比乌斯乘积公式与分圆域次数'),
 'c7primitive':(r'\label{p2:primitive-element}','允许一个非可分生成元的本原元素定理及证明'),
 'c7norm':(r'\section{迹与范数}','乘法映射、范数定义及乘法性'),
 'c7normconjugate':(r'\label{p2:trace-conjugates}','单扩张的共轭根乘积范数公式'),
}
refs={k:(find(s),name) for k,(s,name) in specs.items()}
# 极小多项式的定义位于单扩张结构定理之后，不取本章第一个定义。
refs['c7minimal']=(next(i for i,l in enumerate(lines,1) if i>100 and r'\begin{definition}' in l),'极小多项式与元素次数的定义')
def section(line):
    found=[re.search(r'\\section\{(.+)\}',l)[1] for l in lines[:line] if re.search(r'\\section\{',l)]
    return found[-1]
def reftext(keys):
    parts=[]
    for k in keys.split(','):
        if k.startswith('ex'):
            c,n=k[2:].split(':');parts.append(r'\exref{'+c+'}{'+n+'}')
        else:parts.append(r'\noteref{'+k+'}')
    return '；'.join(parts)
pieces=['% !TEX root = '+MAIN,r'\clearpage\section{第7章：域的基本概念}',
 r'原题据聂灵沼、丁石孙《代数学引论》第三版书页242--245（扫描PDF第252--255页）逐页转录，共43题。题号、条件及子问按教材保留。证明为本册补写；所用定义、定理与证明引用原笔记“域的基本概念”章。该章现存于\path{chapters/Part 2/chapter5.tex}，文件名和当前正文自动章号均不作为教材章号。原笔记中已注释的部分仍按源文件定位，并在文末注明状态。']
audit=[]
for n in range(1,44):
    d,q=DATA[n],QUESTIONS[n]
    end=q['end_book_page'];b=str(q['book_page'])+('--'+str(end) if end!=q['book_page'] else '')
    p=str(q['pdf_page'])+('--'+str(end+10) if end!=q['book_page'] else '')
    source=f'原题：《代数学引论》第三版，书页{b}，扫描PDF第{p}页。'
    pieces += [r'\subsection{习题'+str(n)+'：'+d['title']+'}',r'\label{ex:7:'+str(n)+'}',
               r'\paragraph{题目}',q['text'],r'\paragraph{考点与思路}',d['idea'],
               r'\paragraph{所用结论与原文依据}',reftext(d['refs'])+'。'+source,
               '% 原题来自教材扫描本；证明为本册补写，不声称教材给出了原解。',
               r'\begin{proof}',d['proof'],r'\end{proof}',r'\paragraph{复习提示}',d['hint']]
    audit.append({'exercise':n,**q,'question_sha256':hashlib.sha256(q['text'].encode()).hexdigest()})
(OUT/'chapter7.tex').write_text('\n\n'.join(pieces)+'\n',encoding='utf-8')
s=(OUT/'抽象代数前四章全部习题详解.tex').read_text(encoding='utf-8-sig')
s=s.replace('主文件；第一至第四章习题分别通过 input 加载。','主文件；第一至第四章与第七章习题分别通过 input 加载。')
s=s.replace('抽象代数前四章习题详解','抽象代数习题详解')
s=s.replace(r'第四章1--37题}',r'第四章1--37题\quad 第七章1--43题}')
s=s.replace('第四章37题，共207题','第四章37题、第七章43题，共250题')
s=s.replace('第三、四章题面直接按原教材逐页核对','第三、四、七章题面直接按原教材逐页核对')
s=s.replace('第四章的37题按书页157--161核对，解答按原题展开。','第四章的37题按书页157--161核对；第七章的43题按书页242--245核对，解答按原题展开。第五、六章习题尚未收入本册。')
s=s.replace('这里的第一至第四章均指抽象代数部分','这里的第一至第四章及第七章均指教材抽象代数部分')
s=s.replace(r'\input{chapter4}',r'\input{chapter4}'+'\n\n'+r'\input{chapter7}',1)
registrations=[];rows=[]
for key,(line,name) in refs.items():
    sec=section(line);state='当前源码已注释，未在正文主PDF中启用' if lines[line-1].lstrip().startswith('%') else '当前源码已启用'
    label='原笔记“域的基本概念·'+sec+'”（'+name+'）'
    registrations.append(r'\registerref{'+key+'}{'+label+'}')
    rows.append(r'\phantomsection\label{note:'+key+'}原笔记“域的基本概念”章，“'+sec+'”节 & '+name+r'。\newline\path{chapters/Part 2/chapter5.tex}，第'+str(line)+'行起；'+state+r'。\\')
s=s.replace(r'\title{','\n'.join(registrations)+'\n\n'+r'\title{',1)
end=r'\bottomrule\end{longtable}\normalsize'
s=s.replace(end,'\n'.join(rows)+'\n'+end,1)
end=r'\bottomrule\end{longtable}\end{document}'
idx='\n'.join('7 & '+r'\hyperref[ex:7:'+str(n)+']{'+str(n)+'：'+DATA[n]['title']+r'}\\' for n in range(1,44))
s=s.replace(end,idx+'\n'+end,1)
(OUT/MAIN).write_text(s,encoding='utf-8')
(QA/'原题逐题记录.json').write_text(json.dumps({'source_pdf':r'D:\四川大学学习资料\四川大学大二教材\代数学引论, 第三版 -- 聂灵沼, 丁石孙 .pdf','pages':'书页242--245 / PDF252--255','questions':audit},ensure_ascii=False,indent=2),encoding='utf-8')
for p,h in before.items():
    if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h:raise RuntimeError('生成期间受保护文件发生变化：'+p)
print(json.dumps({'第七章题数':len(DATA),'总题数':250,'主文件':MAIN,'检查范围':'仅编译，不渲染输出PDF'},ensure_ascii=False))
