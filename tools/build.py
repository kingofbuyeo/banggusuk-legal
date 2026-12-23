#!/usr/bin/env python3
"""apps/ 의 마크다운을 정적 사이트로 굽는다.

규칙 하나
---------
`gate.blockers` 를 통과하지 못한 문서는 **HTML 을 만들지 않는다.** 목록에는
「준비 중」으로만 남는다. 초안이 주소만 알면 열리는 상태를 만들지 않는다.

주소
----
    /<앱>/<문서>/            한국어
    /<앱>/en/<문서>/         영어

디렉터리 + index.html 이라 `.html` 이 주소에 드러나지 않는다. 나중에 사용자
지정 도메인으로 옮겨도 주소가 그대로다. 모든 링크는 **상대 경로**다 — 프로젝트
페이지(`/<저장소>/` 아래)와 사용자 지정 도메인(`/` 아래) 양쪽에서 같이 동작해야 한다.
"""
from __future__ import annotations

import html
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate
import render

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"

TITLES = {
    ("privacy", "ko"): "개인정보처리방침", ("privacy", "en"): "Privacy Policy",
    ("terms", "ko"): "서비스 이용약관", ("terms", "en"): "Terms of Service",
    ("location", "ko"): "위치기반서비스 이용약관", ("location", "en"): "Location-Based Services Terms",
}
SITE = "방구석게임즈"
PREPARING = {"ko": "준비 중", "en": "Not yet published"}


def title_of(kind, lang):
    return TITLES.get((kind, lang), kind.replace("-", " ").title())


def page(title, body, lang, up):
    """`up` 은 사이트 뿌리까지의 상대 경로다 (예: '../../')."""
    other = "en" if lang == "ko" else "ko"
    other_label = "English" if lang == "ko" else "한국어"
    nav = (f'<nav class="nav"><a href="{up}">{SITE}</a>'
           f'<a href="{"../" if lang == "ko" else "../../"}">{"위로" if lang == "ko" else "Up"}</a>'
           f'</nav>')
    return ("<!doctype html>\n"
            f'<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{html.escape(title)} · {SITE}</title>\n"
            f"<style>{render.STYLE}</style>\n</head>\n<body>\n<main>\n"
            + nav + body + "\n</main>\n</body>\n</html>\n")


def write(rel: str, content: str):
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


ADS_SRC = ROOT / "ads" / "app-ads.txt"
ADS_PLACEHOLDER = re.compile(r"\{\{|pub-0+\b|pub-XXX", re.I)


def copy_app_ads() -> str:
    """`app-ads.txt` 를 사이트 뿌리로 옮긴다. 없으면 아무 일도 하지 않는다.

    ── 왜 없는 것은 괜찮고 틀린 것은 안 되는가 ────────────────────────
    `app-ads.txt` 는 **허가 목록**이다. 파일이 없으면 크롤러는 「선언하지 않았다」로
    읽고 아무것도 막지 않는다. 그런데 파일이 있는데 내 게시자 ID 가 없으면
    「이 도메인은 그 누구에게도 허가하지 않았다」가 되어 **내 광고가 거부된다.**

    그래서 빈손은 조용히 넘어가고, 자리표시자가 남은 파일은 **크게 실패한다.**
    게이트가 초안 방침을 막는 것과 같은 이유다 — 반쯤 맞는 것이 없는 것보다 나쁘다.
    """
    if not ADS_SRC.is_file():
        return "app-ads.txt 없음 (AdMob 게시자 ID 미확정 — 선언하지 않은 상태)"
    text = ADS_SRC.read_text(encoding="utf-8")
    if ADS_PLACEHOLDER.search(text) or not text.strip():
        raise SystemExit(
            "app-ads.txt 에 자리표시자가 남았다. 이대로 올리면 "
            "「아무에게도 허가하지 않음」이 되어 광고가 거부된다. "
            "실제 AdMob 게시자 ID(pub-…)를 넣거나 파일을 지워라.")
    write("app-ads.txt", text)
    lines = [l for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    return f"app-ads.txt {len(lines)}줄"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    apps = gate.scan(ROOT)
    published = blocked = 0
    index_rows = []

    for app_id, info in sorted(apps.items(), key=lambda kv: kv[1]["meta"].get("order", 99)):
        name = info["meta"]["name"]
        per_lang = {"ko": [], "en": []}

        for (kind, lang), d in sorted(info["docs"].items()):
            title = title_of(kind, lang)
            if d["blockers"]:
                blocked += 1
                per_lang[lang].append(f"<li>{html.escape(title)} — {PREPARING[lang]}</li>")
                continue
            published += 1
            rel = (f"{app_id}/{kind}/index.html" if lang == "ko"
                   else f"{app_id}/en/{kind}/index.html")
            up = "../../" if lang == "ko" else "../../../"
            meta = (f'<p class="meta">{html.escape(name)} · '
                    f'{"시행일" if lang == "ko" else "Effective"} {d["effective"]}</p>')
            write(rel, page(title, meta + render.convert(d["text"]), lang, up))
            href = f"{kind}/" if lang == "ko" else f"{kind}/"
            per_lang[lang].append(f'<li><a href="{href}">{html.escape(title)}</a></li>')

        for lang in ("ko", "en"):
            if not per_lang[lang]:
                continue
            rel = f"{app_id}/index.html" if lang == "ko" else f"{app_id}/en/index.html"
            up = "../" if lang == "ko" else "../../"
            heading = "약관과 방침" if lang == "ko" else "Terms and Policies"
            cross = (f'<p><a href="en/">English</a></p>' if lang == "ko"
                     else '<p><a href="../">한국어</a></p>')
            note = ("" if lang == "ko" else
                    "<p>The Korean text is the original. These English versions are provided "
                    "for convenience; if the two differ, the Korean text governs.</p>")
            write(rel, page(f"{name} · {heading}",
                            f"<h1>{html.escape(name)}</h1><h2>{heading}</h2>"
                            f"<ul>{''.join(per_lang[lang])}</ul>{cross}{note}",
                            lang, up))

        ready = sum(1 for d in info["docs"].values() if not d["blockers"])
        state = "" if ready else " <em>(준비 중)</em>"
        index_rows.append(f'<li><a href="{app_id}/">{html.escape(name)}</a>{state}</li>')

    write("index.html", page(
        f"{SITE} · 약관과 방침",
        f"<h1>{SITE}</h1><h2>약관과 방침</h2><ul>{''.join(index_rows)}</ul>"
        "<p class=\"meta\">각 앱의 개인정보처리방침·이용약관을 여기에서 봅니다.</p>",
        "ko", "./"))
    write(".nojekyll", "")
    ads = copy_app_ads()

    print(f"게시 {published}쪽 · 차단 {blocked}건 · {ads} → {OUT}")
    if blocked:
        print("차단된 문서는 HTML 을 만들지 않았다. `python3 tools/gate.py` 로 이유를 본다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
