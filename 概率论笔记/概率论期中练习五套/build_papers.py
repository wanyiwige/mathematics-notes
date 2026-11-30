"""由同一题库生成五份题目版、答案版与分类索引，不改原复习册。"""
from pathlib import Path
import json
import re

BASE = Path(__file__).resolve().parent
NAMES = ["第一份", "第二份", "第三份", "第四份", "第五份"]


def read(name):
    return json.loads((BASE / "data" / name).read_text(encoding="utf8"))


def latex(text):
    # The standalone papers do not depend on cross-references in the source book.
    text = re.sub(r"\\hyperref\[[^]]+\]\{([^{}]+)\}", r"\1", text)
    text = re.sub(r"(?<!\\)%[^\n]*", "", text)

    def inline(match):
        body = match[1]
        if re.search(r"\\(?:int|iint|iiint|oint)\b", body) and r"\displaystyle" not in body:
            body = r"\displaystyle " + body
        return "$" + body + "$"

    return re.sub(r"(?<![\\$])\$(?!\$)(.*?)(?<!\\)\$(?!\$)", inline, text, flags=re.S).strip()


bank = read("selected_bank.json")
plan = read("paper_plan.json")
metadata = read("calculation_metadata.json")
edits = read("question_edits.json")
concepts = {}
for filename in ("concepts12.json", "concepts34.json", "concepts5.json"):
    concepts.update(read(filename))

all_keys = [key for keys in plan.values() for key in keys]
assert len(all_keys) == len(set(all_keys)) == 50
assert set(all_keys) == set(bank) == set(metadata)
assert set(concepts) == set(plan) == {str(n) for n in range(1, 6)}
manifest = []
for paper in range(1, 6):
    name = NAMES[paper - 1]
    folder = BASE / name
    folder.mkdir(exist_ok=True)
    assert len(concepts[str(paper)]) == 5
    assert len(plan[str(paper)]) == 10
    problems = []
    for index, item in enumerate(concepts[str(paper)], 1):
        problems.append({**item, "number": index, "category": "概念、举例与反例", "source_key": None})
    for index, key in enumerate(plan[str(paper)], 6):
        item = bank[key]
        question = edits.get(key, {}).get("question", item["question"])
        problems.append({**item, **metadata[key], "question": question,
                         "number": index, "source_key": key})

    question_parts, answer_parts = [], []
    for item in problems:
        number = item["number"]
        if number in (1, 6):
            title = "一、概念与举例题（5题）" if number == 1 else "二、计算与应用题（10题）"
            for parts in (question_parts, answer_parts):
                parts.append("\\section*{" + title + "}\n")
        heading = f"\\subsection*{{第{number}题}}\\label{{q:{paper}:{number}}}\n"
        question = latex(item["question"])
        question_parts.append(heading + question + "\n\\medskip\n")
        answer_parts.append(heading + "\\paragraph{题目}\n" + question + "\n")
        answer_parts.append("\\sourceinfo{考点：" + latex(item["topic"]) + "；难度：" + item["difficulty"]
                            + "。来源：" + latex(item["source"]) + "}\n")
        answer_parts.append("\\begin{proof}[解答]\n" + latex(item["solution"]) + "\n\\end{proof}\n")
        manifest.append({"paper": paper, "number": number, "category": item["category"],
                         "topic": item["topic"], "source_key": item["source_key"],
                         "source": item["source"], "question": question,
                         "wording_edit": edits.get(item["source_key"], {}).get("reason")})

    answer_parts.append("\\clearpage\\section*{答案速查}\n\\begin{enumerate}[label=\\arabic*.]\n")
    for item in problems:
        answer_parts.append("\\item " + latex(item["summary"]) + "\n")
    answer_parts.append("\\end{enumerate}\n")
    (folder / "questions.tex").write_text("".join(question_parts), encoding="utf8")
    (folder / "answers.tex").write_text("".join(answer_parts), encoding="utf8")
    for version, content in (("题目版", "questions"), ("答案版", "answers")):
        main = ("% !TEX program = xelatex\n\\input{../排版设置.tex}\n"
                "\\title{概率论期中练习（" + name + "）\\\\\\large " + version + "}\n"
                "\\author{}\\date{}\n\\begin{document}\n\\maketitle\n"
                "\\noindent 本卷共15题：第1至5题为概念、举例或反例题；第6至15题为计算与应用题。"
                "请写清必要条件及计算过程。\\par\n\\input{" + content + "}\n\\end{document}\n")
        (folder / f"{name}_{version}.tex").write_text(main, encoding="utf8")
    classification = [f"# {name}分类与来源\n", "\n| 题号 | 类别 | 考点 | 来源 |\n|---|---|---|---|\n"]
    for item in problems:
        classification.append(f"| {item['number']} | {item['category']} | {item['topic']} | {item['source']} |\n")
    (folder / "分类与来源.md").write_text("".join(classification), encoding="utf8")
(BASE / "data" / "paper_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf8")
print("已生成五份，每份5道概念类题、10道计算应用题，各有题目版与答案版。")
