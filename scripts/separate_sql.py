#!/usr/bin/env python3
"""프로그래머스 폴더에 섞여 들어온 SQL 풀이를 SQL 폴더로 옮긴다.

BaekjoonHub는 SQL 풀이도 `프로그래머스/{레벨}/{문제}/`에 커밋하므로,
푸시될 때마다 이 스크립트가 `.sql` 파일이 있는 문제 폴더를
`SQL/{레벨}/{문제}/`로 옮긴다. 같은 문제가 다시 올라오면 최신 풀이로 덮어쓴다.
"""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "프로그래머스"
DST = ROOT / "SQL"


def main():
    if not SRC.is_dir():
        print("프로그래머스 폴더가 없습니다 — 건너뜀")
        return

    moved = 0
    for tier in sorted(p for p in SRC.iterdir() if p.is_dir()):
        for problem in sorted(p for p in tier.iterdir() if p.is_dir()):
            if not any(f.suffix.lower() == ".sql" for f in problem.iterdir() if f.is_file()):
                continue

            target = DST / tier.name / problem.name
            if target.exists():
                shutil.rmtree(target)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(problem), str(target))
            print(f"이동: {problem.relative_to(ROOT)} → {target.relative_to(ROOT)}")
            moved += 1

        if not any(tier.iterdir()):
            tier.rmdir()

    print(f"SQL 풀이 {moved}개 이동")


if __name__ == "__main__":
    main()
