"""两家虚构小店，访客不重叠，每人最多下一单。无需第三方包。"""
from argparse import ArgumentParser
from fractions import Fraction


def split(dog, rates=(14, 4)):
    """共 1000 人，每组 100 人。返回十七店和五一店的模拟订单数。"""
    if dog not in range(0, 1001, 100):
        raise ValueError("十七店访客数必须是 0 到 1000 之间的整百数")
    return dog // 100 * rates[0], (1000 - dog) // 100 * rates[1]


def total_rate(rows):
    # 输入为每家店的（订单数，访客数）。只在合计后做除法。
    orders = sum(n for n, _ in rows)
    visitors = sum(v for _, v in rows)
    return Fraction(orders, visitors) if visitors else None


def check():
    assert split(800, (12, 2)) == (96, 4)
    assert split(200) == (28, 32)
    assert total_rate([(96, 800), (4, 200)]) == Fraction(1, 10)
    assert total_rate([(28, 200), (32, 800)]) == Fraction(6, 100)
    assert total_rate([(0, 0), (0, 0)]) is None
    for dog in range(0, 1001, 100):
        a, b = split(dog)
        assert a + b == 40 + dog // 10
        assert total_rate([(a, dog), (b, 1000 - dog)]) == Fraction(a + b, 1000)
    assert [v for v in range(0, 1001, 100) if sum(split(v)) == 100] == [600]


if __name__ == "__main__":
    parser = ArgumentParser(description="固定元旦两店转化率，只调整访客分配")
    parser.add_argument("visitors", nargs="?", type=int, choices=range(0, 1001, 100),
                        help="十七店分到的访客数，省略时列出全部方案")
    args = parser.parse_args()
    check()
    counts = range(0, 1001, 100) if args.visitors is None else [args.visitors]
    for v in counts:
        a, b = split(v)
        rate = total_rate([(a, v), (b, 1000 - v)])
        print(f"十七 {v} 人，五一 {1000 - v} 人 | {a} + {b} = {a+b} 单 | 合计转化率 {float(rate):.0%}")
