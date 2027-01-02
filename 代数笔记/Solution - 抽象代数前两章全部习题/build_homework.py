"""从现有详解逐题摘取布置过的习题，不改写原详解。"""
from pathlib import Path
import re,json
BASE=Path(__file__).resolve().parent
OUT=BASE/'留过的习题'
OUT.mkdir(exist_ok=True)
BATCHES=[
 ('第二周',{1:[1,2,4,6,7,8,9,10]}),
 ('第三周',{1:[12,18,21,22,29,30,32,34]}),
 ('调休补课',{1:[39,43,44]}),
 ('第四周',{2:[7,8,10,11,12,15]}),
 ('第五周',{2:[40,42,45]}),
 ('第六周',{2:[39,41,46,47]}),
 ('第七周',{2:[29,30,31,32,36,49]}),
 ('第八周',{2:[38,43,44],3:[1,2,3,8]}),
 ('第九周',{3:[14,15,16,21,23,24]}),
 ('第十周',{3:[19,30,31,58,59,60]}),
 ('第十一周',{3:[35,37,39]}),
 ('第十二周',{3:[51,62],4:[1,2,4]}),
 ('2026.11.26',{4:[5,9,25]}),
 ('2026.12.1',{4:[33,34,35,37]}),
 ('2026.12.3',{7:[1,2,3,6]}),
 ('本次补入',{7:[10,12,13,14]}),
 ('2026.12.15',{7:[22,23,24]}),
 ('2026.12.17',{7:[32,33,43]}),
 ('第八章作业',{8:[1,2,4,5,16,17]}),
]
selected={}
for _,chapters in BATCHES:
 for c,nums in chapters.items():selected.setdefault(c,set()).update(nums)
bank={}
for c in (1,2,3,4,7,8):
 source=(BASE/f'chapter{c}.tex').read_text(encoding='utf-8-sig')
 for block in re.split(r'(?=\\subsection\{习题\d+：)',source)[1:]:
  n=int(re.search(r'\\label\{ex:'+str(c)+r':(\d+)\}',block)[1]);bank[c,n]=block.rstrip()
assigned={(c,n) for c,ns in selected.items() for n in ns}
included=set(assigned)
pending=list(assigned)
while pending:
 key=pending.pop()
 for c,n in re.findall(r'\\exref\{(\d+)\}\{(\d+)\}',bank[key]):
  dep=(int(c),int(n))
  if dep not in included:included.add(dep);pending.append(dep)
dependencies=sorted(included-assigned)
master=(BASE/'抽象代数习题详解.tex').read_text(encoding='utf-8-sig')
preamble=master.split(r'\title{',1)[0]
preamble=preamble.replace('第一至第四章与第七章习题分别通过 input 加载','作业选编各章通过 input 加载')
preamble=preamble.replace(r'\fancyhead[L]{抽象代数习题详解}',r'\fancyhead[L]{抽象代数作业习题详解}')
preamble=preamble.replace(r'\newcommand{\exref}[2]{\hyperref[ex:#1:#2]{第#1章习题#2}}',r'\newcommand{\exref}[2]{\ifcsname selected@#1@#2\endcsname\hyperref[ex:#1:#2]{第#1章习题#2}\else 第#1章习题#2（见完整版）\fi}')
parts=[preamble]
alltext=''; titles={}
for c,nums in sorted(selected.items()):
 source=(BASE/f'chapter{c}.tex').read_text(encoding='utf-8-sig')
 blocks=re.split(r'(?=\\subsection\{习题\d+：)',source)
 header=re.search(r'\\(?:clearpage\s*)?\\?section\{[^\n]+',blocks[0])
 # 章节标题沿用原文；不保留完整版章节导语。
 heading=next(l for l in source.splitlines() if r'\section{' in l)
 kept=[]
 for b in blocks[1:]:
  n=int(re.search(r'\\label\{ex:'+str(c)+r':(\d+)\}',b)[1])
  if n in nums:
   kept.append(b.rstrip());titles[c,n]=b.splitlines()[0]
   parts.append(r'\expandafter\def\csname selected@'+str(c)+'@'+str(n)+r'\endcsname{1}')
 text='% !TEX root = 抽象代数作业习题详解.tex\n'+heading+'\n\n'+'\n\n'.join(kept)+'\n'
 (OUT/f'chapter{c}.tex').write_text(text,encoding='utf-8');alltext+=text
supplement=[r'\clearpage\section{引用习题补充}']
for c,n in dependencies:
 block=bank[c,n].replace(r'\subsection{习题'+str(n)+'：',r'\subsection{第'+str(c)+'章习题'+str(n)+'：',1)
 supplement.append(block);alltext+=block
 parts.append(r'\expandafter\def\csname selected@'+str(c)+'@'+str(n)+r'\endcsname{1}')
(OUT/'supplementary.tex').write_text('% !TEX root = 抽象代数作业习题详解.tex\n'+'\n\n'.join(supplement)+'\n',encoding='utf-8')
count=sum(map(len,selected.values()))
parts += [r'\title{抽象代数作业习题详解}',r'\author{}\date{}',r'\begin{document}\maketitle',
 f'本册作业正文收录已提供清单中的{count}题，按章及原题号排列，题目与详解摘自现有完整版。调休补课的39、43、44题按第一章收录。各题保留全部子问；引用到的未布置习题及其完整证明另列于“引用习题补充”，共{len(dependencies)}题。补充证明引用的习题亦一并收入，引用链接均指向本册。',
 r'\section*{作业清单}',r'\begin{longtable}{p{3cm}p{11cm}}\toprule 批次 & 习题\\\midrule\endhead']
for label,chapters in BATCHES:
 parts.append(label+' & '+'；'.join('第'+str(c)+'章：'+ '、'.join(map(str,ns)) for c,ns in chapters.items())+r'\\')
parts += [r'\bottomrule\end{longtable}',r'\tableofcontents\clearpage']
parts += [r'\input{chapter'+str(c)+'}' for c in sorted(selected)]
parts += [r'\input{supplementary}']
parts += [r'\clearpage\section*{原笔记引用定位}\addcontentsline{toc}{section}{原笔记引用定位}',
 r'下表沿用完整版中各条目的原文定位。源码行号对应完整版整理时的版本。',r'\small\begin{longtable}{p{6.3cm}p{8.0cm}}\toprule 原笔记条目 & 原文位置与内容范围\\\midrule\endhead']
refs=set(re.findall(r'\\(?:noteref|proofref)\{([^}]+)\}',alltext))
for line in master.splitlines():
 m=re.search(r'\\label\{note:([^}]+)\}',line)
 if m and m[1] in refs:parts.append(line)
parts += [r'\bottomrule\end{longtable}\normalsize',r'\end{document}']
(OUT/'抽象代数作业习题详解.tex').write_text('\n\n'.join(parts)+'\n',encoding='utf-8')
(OUT/'作业题号清单.json').write_text(json.dumps({'batches':BATCHES,'selected':{c:sorted(ns) for c,ns in selected.items()},'count':count,'supplementary':dependencies},ensure_ascii=False,indent=2),encoding='utf-8')
print(count,{c:len(ns) for c,ns in selected.items()},'补充',dependencies)
