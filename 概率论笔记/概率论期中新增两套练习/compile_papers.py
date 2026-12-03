"""在各自子文件夹内编译四个PDF，并保存可核对的结果。"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import json
import re
import subprocess

BASE = Path(__file__).resolve().parent


def compile_one(path):
    for attempt in range(1, 4):
        process = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", path.name],
            cwd=path.parent, capture_output=True, text=True, encoding="utf8", errors="replace")
        (BASE / "qa" / f"{path.stem}-pass{attempt}.txt").write_text(process.stdout + process.stderr, encoding="utf8")
        if process.returncode:
            return {"file": str(path.relative_to(BASE)), "exit": process.returncode, "error_tail": process.stdout[-2500:]}
        log = path.with_suffix(".log").read_text(encoding="utf8", errors="replace")
        if not re.search(r"Rerun|Label\(s\) may have changed|out.*changed", log):
            break
    warnings = re.findall(r"^.*(?:Warning:|Overfull|Underfull|Missing character|undefined).*$", log, re.M)
    pages = re.search(r"Output written on .*?\((\d+) pages?\)", log)
    return {"file": str(path.relative_to(BASE)), "exit": 0,
            "pages": int(pages[1]) if pages else None, "passes": attempt, "warnings": warnings}


files = sorted(p for p in BASE.glob("*/*.tex") if p.stem.endswith(("题目版", "答案版")))
assert len(files) == 4, "请先生成两份题目版与答案版入口"
results = []
with ThreadPoolExecutor(max_workers=2) as pool:
    for future in as_completed([pool.submit(compile_one, p) for p in files]):
        result = future.result()
        results.append(result)
        print(json.dumps(result, ensure_ascii=False), flush=True)
(BASE / "qa" / "compile_results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf8")
if any(r["exit"] or r.get("warnings") for r in results):
    raise SystemExit(1)
