"""生成第六、第七份新应用题及其题目版、答案版。"""
from pathlib import Path
import json
import re

BASE = Path(__file__).resolve().parent
AREA_NAMES = {1: "一、事件与概率（6题）", 2: "二、一维随机变量（8题）", 3: "三、联合分布与变量变换（6题）"}


def read(name):
    return json.loads((BASE / "data" / name).read_text(encoding="utf8"))


def area(key):
    if key.startswith("note:"):
        return int(re.search(r":c(\d+):", key)[1])
    week = int(re.search(r":w(\d+)-", key)[1])
    return 1 if week <= 5 else 2 if week <= 9 else 3


def latex(text):
    def inline(match):
        body = match[1]
        if re.search(r"\\(?:int|iint|iiint|oint)\b", body) and r"\displaystyle" not in body:
            body = r"\displaystyle " + body
        return "$" + body + "$"
    return re.sub(r"(?<![\\$])\$(?!\$)(.*?)(?<!\\)\$(?!\$)", inline, text, flags=re.S).strip()


manifest = []
source_keys = []
for paper, name in ((6, "第六份"), (7, "第七份")):
    source = read(f"source_paper{paper}.json")
    items = read(f"paper{paper}.json")
    assert len(items) == 20
    assert {x["source_key"] for x in items} == set(source)
    assert len({x["source_key"] for x in items}) == 20
    assert sum(x["variation"] == "轻改" for x in items) == 18
    assert sum(x["variation"] == "思路变化" for x in items) == 2
    items = sorted(items, key=lambda x: (area(x["source_key"]), x["number"]))
    folder = BASE / name
    folder.mkdir(exist_ok=True)
    questions, answers, classification = [], [], []
    classification.extend([f"# {name}分类与改编来源\n\n", "20道应用题；18道轻改、2道思路变化，不设概念题。\n\n",
                           "| 题号 | 分类 | 考点 | 改编幅度 | 来源与改动 |\n|---|---|---|---|---|\n"])
    previous_area = None
    for number, item in enumerate(items, 1):
        key = item["source_key"]
        group = area(key)
        if group != previous_area:
            for parts in (questions, answers):
                parts.append("\\section*{" + AREA_NAMES[group] + "}\n")
            previous_area = group
        heading = f"\\subsection*{{第{number}题}}\\label{{q:{paper}:{number}}}\n"
        prompt = latex(item["question"])
        questions.append(heading + prompt + "\n\\medskip\n")
        answers.append(heading + "\\paragraph{题目}\n" + prompt + "\n")
        answers.append("\\sourceinfo{考点：" + latex(item["topic"]) + "；难度：" + item["difficulty"]
                       + "。根据" + latex(source[key]["source"]) + "改编。}\n")
        answers.append("\\begin{proof}[解答]\n" + latex(item["solution"]) + "\n\\end{proof}\n")
        classification.append(f"| {number} | {AREA_NAMES[group][2:]} | {item['topic']} | {item['variation']} | {source[key]['source']}；{item['changes']} |\n")
        source_keys.append(key)
        manifest.append({**item, "paper": paper, "number": number, "draft_number": item["number"],
                         "area": group, "source": source[key]["source"], "question": prompt})
    assert [sum(area(x["source_key"]) == a for x in items) for a in (1, 2, 3)] == [6, 8, 6]
    answers.append("\\clearpage\\section*{答案速查}\n\\begin{enumerate}[label=\\arabic*.]\n")
    for item in items:
        answers.append("\\item " + latex(item["summary"]) + "\n")
    answers.append("\\end{enumerate}\n")
    (folder / "questions.tex").write_text("".join(questions), encoding="utf8")
    (folder / "answers.tex").write_text("".join(answers), encoding="utf8")
    (folder / "分类与来源.md").write_text("".join(classification), encoding="utf8")
    for version, content in (("题目版", "questions"), ("答案版", "answers")):
        main = ("% !TEX program = xelatex\n\\input{../排版设置.tex}\n"
                "\\title{概率论期中新增练习（" + name + "）\\\\\\large " + version + "}\n"
                "\\author{}\\date{}\n\\begin{document}\n\\maketitle\n"
                "\\noindent 本卷共20道计算应用题，不设概念题。请写出必要的计算过程；各题的参数及条件以本卷题面为准。\\par\n"
                "\\input{" + content + "}\n\\end{document}\n")
        (folder / f"{name}_{version}.tex").write_text(main, encoding="utf8")
assert len(source_keys) == len(set(source_keys)) == 40
(BASE / "data" / "paper_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf8")
print("已生成两份，每份20道应用题；18道轻改、2道思路变化；各有题目版与答案版。")
