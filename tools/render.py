"""마크다운 → HTML. 의존성이 없다.

`convert`/`inline`/`STYLE` 은 portal_war_server_kotlin 의 deploy/legal/build.py 에서
**그대로** 가져왔다. 이미 6개 문서를 굽고 있는 코드라 여기서 다시 쓰면 새 버그만 생긴다.
새 문법이 필요하면 양쪽을 같이 고친다.
"""
import html
import re

STYLE = """
:root { color-scheme: light dark; }
* { box-sizing: border-box; }
body {
  margin: 0; padding: 24px 18px 72px;
  font: 16px/1.75 -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo",
        "Malgun Gothic", "Noto Sans KR", sans-serif;
  color: #1b1d21; background: #fbfbfc;
  -webkit-text-size-adjust: 100%;
}
main { max-width: 760px; margin: 0 auto; }
h1 { font-size: 1.6rem; line-height: 1.35; margin: 0 0 4px; }
h2 { font-size: 1.18rem; margin: 2.2em 0 .6em; padding-top: .8em; border-top: 1px solid #e3e5e9; }
h3 { font-size: 1.02rem; margin: 1.6em 0 .5em; }
p, li { overflow-wrap: break-word; }
ul, ol { padding-left: 1.3em; }
a { color: #1f6feb; }
code {
  font: .88em/1.5 ui-monospace, SFMono-Regular, Menlo, monospace;
  background: #eef0f3; padding: .12em .38em; border-radius: 4px;
}
pre { background: #eef0f3; padding: 14px 16px; border-radius: 8px; overflow-x: auto; }
pre code { background: none; padding: 0; }
blockquote {
  margin: 1.2em 0; padding: .6em 1em; border-left: 3px solid #c7ccd4;
  background: #f2f3f6; color: #3d424b;
}
blockquote p:first-child { margin-top: 0; }
blockquote p:last-child { margin-bottom: 0; }
/* 표는 좁은 화면에서 가로로만 스크롤한다. 본문이 가로로 밀리면 읽을 수 없다. */
.tablewrap { overflow-x: auto; margin: 1.2em 0; }
table { border-collapse: collapse; width: 100%; font-size: .94rem; }
th, td { border: 1px solid #dfe2e7; padding: 8px 10px; text-align: left; vertical-align: top; }
th { background: #f0f2f5; font-weight: 600; }
hr { border: 0; border-top: 1px solid #e3e5e9; margin: 2.4em 0; }
.meta { color: #6b7280; font-size: .9rem; margin: 0 0 2em; }
.nav { margin: 0 0 2em; font-size: .92rem; }
.nav a { margin-right: 14px; }
@media (prefers-color-scheme: dark) {
  body { color: #e6e8ec; background: #15171a; }
  h2 { border-top-color: #2a2e34; }
  code, pre { background: #22262c; }
  blockquote { background: #1c1f24; border-left-color: #3a4049; color: #c2c7cf; }
  th { background: #22262c; }
  th, td { border-color: #2f343b; }
  hr { border-top-color: #2a2e34; }
  a { color: #6ea8fe; }
  .meta { color: #9aa1ab; }
}
"""


def inline(text):
    """굵게 · 코드 · 링크. 코드 안은 건드리지 않는다."""
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(f"<code>{html.escape(part[1:-1])}</code>")
            continue
        piece = html.escape(part)
        piece = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
                       lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', piece)
        piece = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", piece)
        out.append(piece)
    return "".join(out)


def convert(md):
    lines = md.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]

        if line.startswith("```"):
            i += 1
            block = []
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(lines[i]); i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(block)) + "</code></pre>")
            continue

        if re.match(r"^\s*$", line):
            i += 1; continue

        if re.match(r"^---+\s*$", line):
            out.append("<hr>"); i += 1; continue

        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
            i += 1; continue

        # 표 — 머리줄 다음에 구분줄이 와야 표다.
        if line.lstrip().startswith("|") and i + 1 < len(lines) \
                and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            def cells(row):
                return [c.strip() for c in row.strip().strip("|").split("|")]
            head = cells(line)
            i += 2
            body = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                body.append(cells(lines[i])); i += 1
            rows = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append('<div class="tablewrap"><table><thead><tr>'
                       + "".join(f"<th>{inline(c)}</th>" for c in head)
                       + f"</tr></thead><tbody>{rows}</tbody></table></div>")
            continue

        if line.lstrip().startswith(">"):
            quote = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i])); i += 1
            out.append("<blockquote>" + convert("\n".join(quote)) + "</blockquote>")
            continue

        bullet = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if bullet:
            ordered = bool(re.match(r"^\d+\.$", bullet.group(2)))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines):
                m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if not m: break
                text = m.group(3)
                i += 1
                # 이어지는 들여쓴 줄은 같은 항목이다.
                while i < len(lines) and lines[i].startswith("  ") \
                        and not re.match(r"^\s*([-*]|\d+\.)\s", lines[i]):
                    text += " " + lines[i].strip(); i += 1
                items.append(f"<li>{inline(text)}</li>")
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
            continue

        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#{1,6}\s|```|---+\s*$|\s*[-*]\s|\s*\d+\.\s|\s*\||\s*>)", lines[i]):
            para.append(lines[i]); i += 1
        out.append("<p>" + inline(" ".join(x.strip() for x in para)) + "</p>")

    return "\n".join(out)
