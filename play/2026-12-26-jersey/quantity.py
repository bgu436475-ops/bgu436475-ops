"""模拟骑行服询价。只处理数量这一格，保留原文，拿不准就退回核对。"""
from unicodedata import normalize
import re
import unittest

TO_HALF = str.maketrans("０１２３４５６７８９", "0123456789")
PRICE = 180


def quantity(raw):
    # 这张模拟表只收 1 到 6 位半角或全角数字，允许首尾空白。
    digits = raw.strip().translate(TO_HALF)
    if not re.fullmatch(r"[0-9]{1,6}", digits):
        return None
    return int(digits) or None


def demonstrate():
    for raw in ("１０", "１０¹", "101", "①"):
        folded = normalize("NFKC", raw)
        count = quantity(raw)
        decision = "请核对原件" if count is None else f"{count * PRICE:,} 元"
        print(f"{raw!r} → NFKC 得到 {folded!r}，从原文读取的结果为 {decision}")


class QuantityTests(unittest.TestCase):
    def test_collision(self):
        self.assertTrue("１０¹".isdigit())
        self.assertEqual(normalize("NFKC", "１０¹"), normalize("NFKC", "101"))
        self.assertEqual((int(normalize("NFKC", "１０¹")) - 10) * PRICE, 16380)

    def test_accept(self):
        for raw, expected in (("10", 10), ("１０", 10), (" １0 ", 10),
                              ("101", 101), ("999999", 999999)):
            with self.subTest(raw=raw):
                self.assertEqual(quantity(raw), expected)

    def test_review(self):
        for raw in ("１０¹", "①", "1 0", "10件", "0", "1000000", "", "-1", "1.5"):
            with self.subTest(raw=raw):
                self.assertIsNone(quantity(raw))


if __name__ == "__main__":
    demonstrate()
    unittest.main(verbosity=2)
