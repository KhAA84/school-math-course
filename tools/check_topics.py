"""Проверка всех готовых тем: python3 tools/check_topics.py [--links]

Состав файлов, номера заданий, разборы и ответы, отсутствие ответов в topics/, рисунки, свежесть PDF.
С --links дополнительно открывает все внешние ссылки (нужны сеть и curl).
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(((?:[^()\s]|\([^()\s]*\))+)\)")
problems = []


def numbers(path, pattern):
    return [int(n) for n in re.findall(pattern, path.read_text(), re.M)]


topics = sorted(p for p in (ROOT / "topics").iterdir() if p.is_dir())
for topic in topics:
    solution = ROOT / "solutions" / topic.name
    needed = [topic / f"{n}.{e}" for n in ("theory", "practice", "tasks") for e in ("md", "pdf")]
    needed += [solution / n for n in ("answers.md", "solutions.md", "check.py")]
    missing = [str(p.relative_to(ROOT)) for p in needed if not p.exists()]
    if missing:
        problems.append(f"{topic.name}: нет файлов {', '.join(missing)}")
        continue
    for path, pattern in (
        (topic / "tasks.md", r"^\*\*(\d+)\.\*\*"),
        (solution / "solutions.md", r"^\*\*(\d+)\.\*\*"),
        (solution / "answers.md", r"^\| (\d+) \|"),
    ):
        if numbers(path, pattern) != list(range(1, 21)):
            problems.append(f"{path.relative_to(ROOT)}: номера не 1–20 по порядку")
    if re.search(r"ответ:", (topic / "tasks.md").read_text(), re.I):
        problems.append(f"{topic.name}/tasks.md: похоже на ответ")
    for md in topic.glob("*.md"):
        text = md.read_text()
        if "solutions" in text:
            problems.append(f"{topic.name}/{md.name}: упоминание solutions/")
        for link in LINK.findall(text):
            if not link.startswith("http") and ("/" in link or not (topic / link).exists()):
                problems.append(f"{topic.name}/{md.name}: ссылка {link} ведёт за пределы папки или в никуда")
        # время файлов после git clone ничего не значит, поэтому только для изменённых
        changed = subprocess.run(["git", "status", "--porcelain", "--", md], cwd=ROOT, capture_output=True, text=True)
        if changed.stdout and md.stat().st_mtime > md.with_suffix(".pdf").stat().st_mtime:
            problems.append(f"{topic.name}/{md.name}: PDF старше исходника, пересобери")

if "--links" in sys.argv:
    files = [*ROOT.glob("*.md"), *(ROOT / "topics").rglob("*.md"), *(ROOT / "solutions").rglob("*.md")]
    urls = sorted({u for f in files for u in LINK.findall(f.read_text()) if u.startswith("http")})

    def status(url):
        command = ["curl", "-sL", "-o", "/dev/null", "-m", "25", "-A", "Mozilla/5.0", "-w", "%{http_code}"]
        return subprocess.run([*command, quote(url, safe=":/?=&%()_-.,")], capture_output=True, text=True).stdout

    with ThreadPoolExecutor(6) as pool:
        problems += [f"ссылка не открылась ({code}): {url}" for url, code in zip(urls, pool.map(status, urls)) if code != "200"]
    print(f"ссылок проверено: {len(urls)}")

print(f"тем проверено: {len(topics)}")
print("\n".join(problems) or "замечаний нет")
sys.exit(bool(problems))
