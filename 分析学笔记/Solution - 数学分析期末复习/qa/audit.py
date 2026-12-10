from pathlib import Path
import re,json,collections
ROOT=Path(__file__).resolve().parents[1]
scope=json.loads((ROOT/'题号清单.json').read_text(encoding='utf-8'))
all_counts={'11.3':8,'13.4':2,'15.2':15,'15.3':11,'16.2':10,'16.3':9,'16.4':3,'16.5':4}
expected={f'{s}.{i}' for s,nums in scope.items() for i in (range(1,all_counts[s]+1) if nums=='全部' else nums)}
found=[]; citation_errors=[]; ids=set(r['编号'] for r in json.loads((ROOT/'qa'/'第二部分知识点索引.json').read_text(encoding='utf-8')))
for p in sorted(ROOT.glob('chapter*.tex')):
    text=p.read_text(encoding='utf-8')
    found+=re.findall(r'\\problem\{([^}]+)\}',text)
    for basis in re.findall(r'\\basis\{([^}]*)\}',text):
        for num in re.findall(r'(?<![\d.])\d+\.\d+\.\d+(?![\d.])',basis):
            if int(num.split('.')[0])<=5 and num not in ids: citation_errors.append((p.name,num))
counts=collections.Counter(found)
missing=sorted(expected-set(found)); extras=sorted(set(found)-expected)
report={'expected_regular_problems':len(expected),'actual_regular_problems':sum(x in expected for x in found),'additional_computational_exercises':extras,'missing':missing,'duplicates':[x for x,c in counts.items() if c>1],'invalid_part2_citations':citation_errors,'per_section':{s:sum(x.rsplit('.',1)[0]==s for x in found) for s in scope}}
(ROOT/'qa'/'coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
assert not missing and not report['duplicates'] and not citation_errors
