#!/usr/bin/env python3
"""업로드된 풀이를 Algorithm/ · SQL/ 아래 플랫폼별 폴더로 정리한다.

BaekjoonHub(백준 · 프로그래머스 · SWEA)와 LeetHub(LeetCode)는 풀이를
저장소 최상위의 `{플랫폼}/{난이도}/{문제}/`에 커밋한다. 푸시될 때마다
이 스크립트가 문제 폴더를 옮긴다.

  - `.sql` 파일이 있는 문제  → SQL/{플랫폼}/{난이도}/{문제}/
  - 그 외 문제              → Algorithm/{플랫폼}/{난이도}/{문제}/

같은 문제가 다시 올라오면 최신 풀이로 덮어쓴다.
"""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
PLATFORMS = ["백준", "프로그래머스", "SWEA", "LeetCode"]


def is_sql(problem):
    return any(f.suffix.lower() == ".sql" for f in problem.iterdir() if f.is_file())


def remove_if_empty(path):
    if path.is_dir() and not any(path.iterdir()):
        path.rmdir()


def main():
    moved = 0
    for platform in PLATFORMS:
        src = ROOT / platform
        if not src.is_dir():
            continue

        for tier in sorted(p for p in src.iterdir() if p.is_dir()):
            for problem in sorted(p for p in tier.iterdir() if p.is_dir()):
                category = "SQL" if is_sql(problem) else "Algorithm"
                target = ROOT / category / platform / tier.name / problem.name
                if target.exists():
                    shutil.rmtree(target)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(problem), str(target))
                print(f"이동: {problem.relative_to(ROOT)} → {target.relative_to(ROOT)}")
                moved += 1
            remove_if_empty(tier)
        remove_if_empty(src)

    print(f"풀이 {moved}개 이동")


if __name__ == "__main__":
    main()
