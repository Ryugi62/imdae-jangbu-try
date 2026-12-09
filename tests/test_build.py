import os, re, sys, unittest, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build

class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = build.build()
        cls.gn = open(os.path.join(cls.out, "gn", "index.html"), encoding="utf-8").read()

    def test_trial_button_goes_to_region_redirect(self):
        self.assertIn('id="try" href="ex/"', self.gn)
        self.assertIn('id="try2" href="ex/"', self.gn)

    def test_all_regions_open_view_only_example(self):
        for c in ["gn","bs","dg","gb","cn","jn","sj"]:
            page = open(os.path.join(self.out, c, "index.html"), encoding="utf-8").read()
            self.assertIn("예시 장부 바로 보기", page)
            self.assertIn("보기 전용", page)
            self.assertNotIn("사본 링크를 답장", page)
            ex = open(os.path.join(self.out, c, "ex", "index.html"), encoding="utf-8").read()
            self.assertIn(build.EXAMPLE, ex)
            self.assertIn('http-equiv="refresh"', ex)
        self.assertTrue(os.path.exists(os.path.join(self.out, "ex", "index.html")))

    def test_example_is_separate_from_self_original(self):
        self.assertIn("1UVyN1v56eQgcm6NOnvRv1_0FTxw0x9J59T2c9vohy0Q", build.EXAMPLE)
        self.assertNotIn("1SURJKoHcGjFIiTGMGMlx5Mehc8_NTtGUWmyTwvWkIl8", build.EXAMPLE)

    def test_contact_mail_has_region_code(self):
        m = re.search(r'id="ask" href="(mailto:[^"]+)"', self.gn)
        self.assertTrue(m)
        subj = up.parse_qs(up.urlparse(m.group(1)).query)["subject"][0]
        self.assertIn("[임대장부 문의 gn]", subj)

    def test_no_payment_and_kmong_not_in_trial_button(self):
        self.assertNotIn("<input", self.gn)
        self.assertNotIn("kmong", re.search(r'id="try" href="([^"]+)"', self.gn).group(1))
        self.assertNotIn("/copy", self.gn)
        self.assertEqual(self.gn.count("kmong.com/gig/827995"), 1)

    def test_no_external_scripts(self):
        self.assertNotRegex(self.gn, r"<script")
        self.assertNotRegex(self.gn, r'(src|href)="https?://(?!kmong\.com)')

    def test_images_exist(self):
        for src in re.findall(r'src="\.\./(assets/[^"]+)"', self.gn):
            self.assertTrue(os.path.exists(os.path.join(self.out, src)))

    def test_base_url_matches_repo(self):
        self.assertEqual(build.BASE, "https://ryugi62.github.io/imdae-jangbu-try")

    def test_all_dm_region_entries_exist(self):
        for c in ["gn","bs","dg","gb","cn","jn","sj"]:
            self.assertTrue(os.path.exists(os.path.join(self.out, c, "index.html")))

    def test_common_dm_entry_kr_exists(self):  # 12/9 3,000통 확대분(지역 코드 없는 새 주소) 공통판
        page = open(os.path.join(self.out, "kr", "index.html"), encoding="utf-8").read()
        self.assertIn("[임대장부 문의 kr]", up.unquote(page))
        self.assertTrue(os.path.exists(os.path.join(self.out, "kr", "ex", "index.html")))

    def test_landing_speaks_to_equipment(self):
        self.assertIn("어느 장비가 어느 현장에", self.gn)
        self.assertIn("예시 화면(가설재 임대 데모 데이터)", self.gn)
        self.assertNotIn("나간 자재", self.gn)

if __name__ == "__main__":
    unittest.main()
