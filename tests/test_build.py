import os, re, sys, unittest, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build

class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = build.build()
        cls.gn = open(os.path.join(cls.out, "gn", "index.html"), encoding="utf-8").read()

    def test_trial_button_has_region_code(self):
        m = re.search(r'id="try" href="(mailto:[^"]+)"', self.gn)
        self.assertTrue(m)
        subj = up.parse_qs(up.urlparse(m.group(1)).query)["subject"][0]
        self.assertIn("[임대장부 체험 gn]", subj)

    def test_no_payment_and_kmong_not_in_trial_button(self):
        self.assertNotIn("<input", self.gn)
        self.assertNotIn("kmong", re.search(r'id="try" href="([^"]+)"', self.gn).group(1))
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

    def test_landing_speaks_to_equipment(self):
        self.assertIn("어느 장비가 어느 현장에", self.gn)
        self.assertIn("예시 화면(가설재 임대 데모 데이터)", self.gn)
        self.assertNotIn("나간 자재", self.gn)

if __name__ == "__main__":
    unittest.main()
