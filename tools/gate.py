#!/usr/bin/env python3
"""문서 한 건이 **공개해도 되는 상태인지**만 판정한다. 법률 승인이 아니다.

왜 문서마다 따로 보는가
-----------------------
원본(portal_war_server_kotlin/deploy/legal/check_release.py)은 한 건이라도 걸리면
전부를 막았다. 서버에 rsync 로 통째로 밀어넣는 구조에서는 그게 맞다.

여기는 다르다. 앱이 둘이고 앞으로 더 늘어난다. 한 앱의 초안 때문에 다른 앱의
확정된 방침까지 내려가면, **게시되어 있어야 효력이 있는 문서**(개인정보 보호법
제30조)가 남의 사정으로 사라진다. 그래서 판정은 문서 단위다.

통과하지 못한 문서는 HTML 이 **아예 만들어지지 않는다.** 숨긴 페이지를 두고
링크만 빼는 방식은, 주소를 아는 사람에게는 초안이 그대로 공개된 것과 같다.
"""
from __future__ import annotations

from datetime import date as _date
from pathlib import Path
import re

# 초안임을 스스로 밝히는 표현들. 하나라도 남아 있으면 확정본이 아니다.
DRAFT = re.compile(
    r"\{\{.*?\}\}|초안|게시\s*전|시행\s*전|\bdraft\b|pre-publication|not yet effective",
    re.I)


def blockers(text: str, lang: str) -> list[str]:
    """막는 이유를 전부 모아 돌려준다. 빈 목록이면 통과다."""
    found = []
    if DRAFT.search(text):
        found.append("초안 표시 또는 {{자리표시자}} 가 남아 있다")

    label = "Effective date" if lang == "en" else "시행일"
    m = re.search(rf"^- {label}: (\d{{4}}-\d{{2}}-\d{{2}})\s*$", text, re.M)
    if not m:
        found.append(f"시행일이 없다 — `- {label}: YYYY-MM-DD` 한 줄이 있어야 한다")
    else:
        try:
            _date.fromisoformat(m.group(1))
        except ValueError:
            found.append(f"시행일이 날짜가 아니다: {m.group(1)}")
    return found


def effective_date(text: str, lang: str) -> str | None:
    label = "Effective date" if lang == "en" else "시행일"
    m = re.search(rf"^- {label}: (\d{{4}}-\d{{2}}-\d{{2}})\s*$", text, re.M)
    return m.group(1) if m else None


def scan(root: Path) -> dict:
    """apps/ 전체를 훑어 {앱: {문서키: {...}}} 를 돌려준다."""
    import json
    apps = {}
    for app_dir in sorted(p for p in (root / "apps").iterdir() if p.is_dir()):
        meta = json.loads((app_dir / "app.json").read_text(encoding="utf-8"))
        docs = {}
        for md in sorted((app_dir / "docs").glob("*.md")):
            kind, lang = md.stem.rsplit(".", 1)
            text = md.read_text(encoding="utf-8")
            docs[(kind, lang)] = {
                "path": md,
                "text": text,
                "blockers": blockers(text, lang),
                "effective": effective_date(text, lang),
            }
        apps[app_dir.name] = {"meta": meta, "docs": docs}
    return apps


if __name__ == "__main__":
    import sys
    root = Path(__file__).resolve().parent.parent
    ok = blocked = 0
    for app, info in scan(root).items():
        print(f"\n{app}  ({info['meta']['name']})")
        for (kind, lang), d in sorted(info["docs"].items()):
            if d["blockers"]:
                blocked += 1
                print(f"  ✗ {kind}.{lang}")
                for b in d["blockers"]:
                    print(f"      {b}")
            else:
                ok += 1
                print(f"  ✓ {kind}.{lang}  (시행일 {d['effective']})")
    print(f"\n게시 가능 {ok}건 · 차단 {blocked}건")
    print("차단은 기술 검사 결과일 뿐 법률 판단이 아니다. 통과시키려고 표시만 지우지 않는다.")
    sys.exit(0)
