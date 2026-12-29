"""Create a reading note or rebuild the paper index."""
import argparse
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "01-Papers"


def rebuild():
    rows = ["# 論文索引", "", "[回首頁](../README.md)", "",
            "| 出版年 | 論文 | 主題 | 閱讀 | 簡報 | 復現 |", "|---|---|---|---|---|---|"]
    for note in sorted(PAPERS.glob("*/*/README.md"), reverse=True):
        lines = note.read_text(encoding="utf-8").splitlines()
        folder = note.parent.relative_to(PAPERS)
        fields = dict(line[2:].split("：", 1) for line in lines
                      if line.startswith("- ") and "：" in line)
        title = next((s[2:] for s in lines if s.startswith("# ")), folder.name)
        cells = [folder.parent.name, f"[{title}]({folder.as_posix()}/README.md)"]
        cells.extend(fields.get(key) or "—" for key in ("主題", "閱讀", "簡報", "復現"))
        rows.append("| " + " | ".join(c.replace("|", r"\|") for c in cells) + " |")
    if len(rows) == 5:
        rows.extend(["", "尚未收錄論文。[新增第一篇](../README.md)"])
    (PAPERS / "README.md").write_text("\n".join(rows) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="新增論文，省略所有參數時只更新索引")
    parser.add_argument("paper", nargs="*", metavar="出版年 短名 標題 網址")
    args = parser.parse_args().paper
    if args:
        if len(args) != 4:
            parser.error("請提供出版年、短名、標題與網址，含空格的標題請加引號")
        year, slug, title, url = args
        if not re.fullmatch(r"[0-9]{4}", year) or not re.fullmatch(r"[\w-]+", slug):
            parser.error("年份須為四位數，短名限文字、數字、底線與連字號")
        dest = PAPERS / year / slug
        if dest.exists():
            parser.error(f"已存在，保留原有筆記：{dest}")
        shutil.copytree(ROOT / "Templates/paper", dest)
        note = dest / "README.md"
        body = note.read_text(encoding="utf-8").split("\n", 3)[3]
        note.write_text(f"# {title}\n\n- 來源：{url}\n{body}", encoding="utf-8")
        print(note)
    rebuild()


if __name__ == "__main__":
    main()
