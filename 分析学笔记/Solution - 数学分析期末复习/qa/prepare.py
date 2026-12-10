from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
scope={
'11.1':[2,3,4,5,6,7,8,9,10,12,13,14,15],
'11.2':[1,2,4,5,6,7,8,9,10,11,12,13,14], '11.3':'全部',
'12.1':[1,3,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22],
'12.2':[1,2,3,4,5,7,8,11,12,13,15,17,18], '12.3':[1,3,4,5,7,8],
'12.4':[1,3,5,6,7,9,11,12,13,14], '12.6':[1,2,3,4,5,6,8,9,10,12,13],
'12.7':[1,4,5,6,7,8,9,10,12,13,14],
'13.1':[2,3,4,5], '13.2':[2,3,4,5,6,7,8,9,11,12,13,14,15,16,17,18,19],
'13.3':[1,2,3,4,5,6,7,8,9,11,12,13,14,15,16], '13.4':'全部',
'14.1':[1,2,3,4,6,8,9,10], '14.2':[1,2,3,4],
'14.3':[1,2,3,4,5,8,9,11,12,13,14,15,16,17,18],
'14.5':[1,2,4,6,9,10,11,13,16,17],
'15.1':[1,2,3,4,5,6,8,9,11], '15.2':'全部','15.3':'全部',
'16.1':[1,2,3,4,6,8,9,10], '16.2':'全部','16.3':'全部','16.4':'全部','16.5':'全部'}
(ROOT/'题号清单.json').write_text(json.dumps(scope,ensure_ascii=False,indent=2),encoding='utf-8')
notes=ROOT.parent/'chapters'/'part2'
envs='definition|theorem|proposition|lemma|corollary|remark|example|construction|problem|axiom|prp|note|ill'
records=[]
for p in sorted(notes.glob('chapter[0-9][0-9]/section*.tex')):
    ch=int(p.parent.name[-2:]); sec=int(p.stem[-2:]); s=p.read_text(encoding='utf-8'); s=re.sub(r'(?m)(?<!\\)%.*$','',s)
    for k,m in enumerate(re.finditer(r'\\begin\{('+envs+r')\}(.*?)(?=\\end\{\1\})',s,re.S),1):
        body=m[2].strip(); records.append({'编号':f'{ch}.{sec}.{k}','类型':m[1],'文件':str(p.relative_to(ROOT.parent)),'文字':body[:850]})
(ROOT/'qa'/'第二部分知识点索引.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
print('明确指定大题数',sum(len(x) for x in scope.values() if isinstance(x,list)),'另有全部习题节',sum(x=='全部' for x in scope.values()))
print('\n'.join(r['编号']+' '+r['类型']+' '+re.sub(r'\s+',' ',r['文字'])[:130] for r in records if r['编号'].startswith('1.')))
