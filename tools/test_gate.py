#!/usr/bin/env python3
"""이 저장소의 안전장치는 게이트 하나뿐이다. 그래서 시험이 지킨다.

    python3 -m unittest discover -s tools -p 'test_*.py'
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import gate  # noqa: E402

CONFIRMED = """# 개인정보처리방침 — 시험용

- 시행일: 2026-01-01

본문이다.
"""


class 게이트가_무엇을_막는가(unittest.TestCase):
    def test_확정본은_통과한다(self):
        """양성 대조. 이게 실패하면 아래 음성 결과는 아무것도 증명하지 못한다."""
        self.assertEqual(gate.blockers(CONFIRMED, "ko"), [])

    def test_초안_표시가_남으면_막는다(self):
        self.assertTrue(gate.blockers(CONFIRMED.replace("본문이다.", "초안이다."), "ko"))

    def test_자리표시자가_남으면_막는다(self):
        self.assertTrue(gate.blockers(CONFIRMED.replace("본문이다.", "{{운영자}}"), "ko"))

    def test_시행일이_없으면_막는다(self):
        self.assertTrue(gate.blockers(CONFIRMED.replace("- 시행일: 2026-01-01", ""), "ko"))

    def test_날짜가_아닌_시행일을_막는다(self):
        self.assertTrue(gate.blockers(CONFIRMED.replace("2026-01-01", "2026-13-45"), "ko"))

    def test_영문은_영문_딱지를_본다(self):
        """한국어 딱지가 붙은 영문 문서는 시행일이 없는 것으로 본다."""
        self.assertTrue(gate.blockers(CONFIRMED, "en"))


class 빌더가_막힌_문서를_굽지_않는가(unittest.TestCase):
    """게이트가 판정만 하고 빌더가 무시하면 아무 의미가 없다. 실제로 구워 본다."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT / "tools", self.tmp / "tools")
        (self.tmp / "apps/시험앱/docs").mkdir(parents=True)
        (self.tmp / "apps/시험앱/app.json").write_text(
            json.dumps({"name": "시험앱", "order": 1}), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def 굽는다(self):
        r = subprocess.run([sys.executable, str(self.tmp / "tools/build.py")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return self.tmp / "site"

    def test_확정본은_HTML_이_생긴다(self):
        """양성 대조."""
        (self.tmp / "apps/시험앱/docs/privacy.ko.md").write_text(CONFIRMED, encoding="utf-8")
        site = self.굽는다()
        self.assertTrue((site / "시험앱/privacy/index.html").is_file())

    def test_초안은_HTML_이_아예_없다(self):
        """링크만 빼는 것으로는 부족하다 — 주소를 아는 사람에게는 공개된 것과 같다."""
        (self.tmp / "apps/시험앱/docs/privacy.ko.md").write_text(
            CONFIRMED.replace("본문이다.", "초안이다."), encoding="utf-8")
        site = self.굽는다()
        self.assertFalse((site / "시험앱/privacy/index.html").exists())
        # 본문 한 조각도 사이트 어디에도 없어야 한다.
        for f in site.rglob("*.html"):
            self.assertNotIn("초안이다", f.read_text(encoding="utf-8"))

    def test_한_앱이_막혀도_다른_앱은_게시된다(self):
        """한 건 때문에 전부 내려가면, 효력 있는 방침이 남의 사정으로 사라진다."""
        (self.tmp / "apps/시험앱/docs/privacy.ko.md").write_text(CONFIRMED, encoding="utf-8")
        (self.tmp / "apps/막힌앱/docs").mkdir(parents=True)
        (self.tmp / "apps/막힌앱/app.json").write_text(
            json.dumps({"name": "막힌앱", "order": 2}), encoding="utf-8")
        (self.tmp / "apps/막힌앱/docs/privacy.ko.md").write_text(
            "# 초안\n\n막혀야 한다.", encoding="utf-8")
        site = self.굽는다()
        self.assertTrue((site / "시험앱/privacy/index.html").is_file())
        self.assertFalse((site / "막힌앱/privacy/index.html").exists())


class 실제_문서의_현재_상태(unittest.TestCase):
    def test_지금은_여덟_건이_모두_막혀_있다(self):
        """확정되면 이 시험이 실패한다 — 그때 숫자가 아니라 이 시험을 지운다.

        지금 상태를 못 박아 두는 이유는, 초안이 조용히 통과하는 변경을 잡기
        위해서다. 확정은 운영자가 하는 일이고, 그때는 이 시험이 할 일이 끝난다.
        """
        apps = gate.scan(ROOT)
        열린_것 = [f"{a}/{k}.{l}" for a, info in apps.items()
                   for (k, l), d in info["docs"].items() if not d["blockers"]]
        self.assertEqual(열린_것, [], f"예상치 못하게 게시 가능해졌다: {열린_것}")


if __name__ == "__main__":
    unittest.main()


class app_ads_txt_를_어떻게_다루는가(unittest.TestCase):
    """`app-ads.txt` 는 허가 목록이라 **틀린 것이 없는 것보다 나쁘다.**

    파일이 없으면 크롤러는 「선언하지 않았다」로 읽고 아무것도 막지 않는다.
    파일이 있는데 내 게시자 ID 가 없으면 「누구에게도 허가하지 않았다」가 되어
    내 광고가 거부된다. 그래서 빈손은 통과시키고 반쯤 채운 것은 막는다.
    """

    def setUp(self):
        import importlib
        import build
        self.build = importlib.reload(build)
        self.tmp = Path(tempfile.mkdtemp())
        self.build.OUT = self.tmp / "site"
        self.build.ADS_SRC = self.tmp / "ads" / "app-ads.txt"
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def _put(self, text):
        self.build.ADS_SRC.parent.mkdir(parents=True, exist_ok=True)
        self.build.ADS_SRC.write_text(text, encoding="utf-8")

    def test_진짜_게시자_ID_는_그대로_옮겨진다(self):
        """양성 대조. 이게 안 되면 아래 거절들은 아무것도 증명하지 못한다."""
        real = "google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n"
        self._put(real)
        self.assertIn("1줄", self.build.copy_app_ads())
        self.assertEqual(real, (self.build.OUT / "app-ads.txt").read_text(encoding="utf-8"))

    def test_파일이_없으면_조용히_넘어간다(self):
        self.assertIn("없음", self.build.copy_app_ads())
        self.assertFalse((self.build.OUT / "app-ads.txt").exists())

    def test_자리표시자가_남으면_실패한다(self):
        for bad in ("google.com, {{게시자ID}}, DIRECT, f08c47fec0942fa0\n",
                    "google.com, pub-0000000000000000, DIRECT, f08c47fec0942fa0\n",
                    "google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n"):
            with self.subTest(bad=bad.strip()):
                self._put(bad)
                with self.assertRaises(SystemExit):
                    self.build.copy_app_ads()
                self.assertFalse((self.build.OUT / "app-ads.txt").exists())

    def test_빈_파일도_실패한다(self):
        """빈 파일은 「아무에게도 허가하지 않음」이다 — 없는 것과 다르다."""
        self._put("\n  \n")
        with self.assertRaises(SystemExit):
            self.build.copy_app_ads()
