#!/usr/bin/env python3
"""README의 풀이 현황 표를 디렉터리 구조에서 다시 계산해 갱신한다.

마커(<!-- STATS:START --> ~ <!-- STATS:END -->) 사이만 교체하므로
나머지 README 내용은 손대지 않는다.
"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

START = "<!-- STATS:START -->"
END = "<!-- STATS:END -->"

# 플랫폼별 난이도 정렬 순서와 라벨 함수
PLATFORMS = {
    "백준": (["Bronze", "Silver", "Gold", "Platinum", "Diamond", "Ruby"], lambda d: d),
    "프로그래머스": (["0", "1", "2", "3", "4", "5"], lambda d: f"Lv.{d}"),
    "SWEA": (["D1", "D2", "D3", "D4", "D5"], lambda d: d),
    "LeetCode": (["Easy", "Medium", "Hard"], lambda d: d),
}

# 분류별: (폴더명, 표 제목)
CATEGORIES = [
    ("Algorithm", "🧩 Algorithm"),
    ("SQL", "🗄 SQL"),
]


def sort_key(order):
    """알려진 난이도는 정해진 순서대로, 모르는 난이도는 뒤에 이름순으로."""
    def key(name):
        return (order.index(name), "") if name in order else (len(order), name)
    return key


def count_platform(base, order, label):
    """플랫폼 폴더를 훑어 (총 문제 수, '난이도 n · 난이도 n' 문자열)을 돌려준다."""
    if not base.is_dir():
        return 0, ""

    tiers = sorted((d for d in base.iterdir() if d.is_dir()), key=lambda d: sort_key(order)(d.name))

    parts, total = [], 0
    for tier in tiers:
        n = sum(1 for p in tier.iterdir() if p.is_dir())
        if n:
            parts.append(f"{label(tier.name)} {n}")
            total += n
    return total, " · ".join(parts)


def count_languages():
    """확장자별 풀이 파일 수를 센다."""
    counts = {}
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() in {".md", ".json", ".yml", ".yaml"}:
            continue
        counts[path.suffix.lower()] = counts.get(path.suffix.lower(), 0) + 1
    return counts


def build_table():
    """분류마다 플랫폼별 표를 만들고, 맨 아래에 전체 합계를 붙인다."""
    blocks, grand = [], 0
    for category, title in CATEGORIES:
        rows, subtotal = [], 0
        for platform, (order, label) in PLATFORMS.items():
            total, detail = count_platform(ROOT / category / platform, order, label)
            if total:
                rows.append(f"| [{platform}](./{category}/{platform}) | {total} | {detail} |")
                subtotal += total
        if not rows:
            continue

        blocks.append("\n".join([
            f"### {title}",
            "",
            "| 플랫폼 | 문제 수 | 난이도별 |",
            "| --- | --- | --- |",
            *rows,
            f"| **소계** | **{subtotal}** | |",
        ]))
        grand += subtotal

    blocks.append(f"**전체 합계: {grand}문제**")
    return "\n\n".join(blocks), grand


def main():
    if not README.exists():
        sys.exit("README.md를 찾을 수 없습니다.")

    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit(f"README.md에 {START} / {END} 마커가 없습니다.")

    table, grand = build_table()
    block = f"{START}\n\n{table}\n\n{END}"

    new_text = re.sub(
        re.escape(START) + r".*?" + re.escape(END),
        lambda _: block,
        text,
        flags=re.DOTALL,
    )

    if new_text == text:
        print(f"변경 없음 (총 {grand}문제)")
        return

    README.write_text(new_text, encoding="utf-8")
    print(f"README 갱신 완료 (총 {grand}문제)")
    for ext, n in sorted(count_languages().items(), key=lambda kv: -kv[1]):
        print(f"  {ext}: {n}")


if __name__ == "__main__":
    main()
