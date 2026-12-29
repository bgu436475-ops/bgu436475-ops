"""五一 vs 白菜。独立公平六面骰，按面枚举，重复点数也要保留。"""
from collections import Counter
from itertools import product

CAT = (4, 4, 4, 4, 4, 1)
BAIC = (3, 3, 3, 3, 3, 6)


def duel(n):
    """列举双方各掷 n 次的所有面组合，按白菜的视角数胜、平、负。"""
    results = Counter()
    for rolls in product(range(6), repeat=2 * n):
        me = sum(BAIC[i] for i in rolls[:n])
        cat = sum(CAT[i] for i in rolls[n:])
        results[(me > cat) - (me < cat)] += 1
    return results[1], results[0], results[-1]


def margins(n):
    """另一种算法。每轮把已有分差分别加上 -1、2、5，合并相同分差。"""
    counts = Counter({0: 1})
    for _ in range(n):
        next_counts = Counter()
        for gap, ways in counts.items():
            for change, weight in [(-1, 25), (2, 10), (5, 1)]:
                next_counts[gap + change] += ways * weight
        counts = next_counts
    return (sum(v for k, v in counts.items() if k > 0), counts[0],
            sum(v for k, v in counts.items() if k < 0))


if __name__ == "__main__":
    assert sum(CAT) == sum(BAIC) == 21
    cat, me = (4, 4, 1), (3, 3, 6)
    assert sum(me) == 12 and sum(cat) == 9
    assert [a > b for a, b in zip(cat, me)] == [True, True, False]
    for n in (1, 2, 3):
        win, draw, loss = duel(n)
        assert (win, draw, loss) == margins(n)
        assert win + draw + loss == 36 ** n
        print(f"各掷 {n} 次，白菜胜 {win}，平 {draw}，五一胜 {loss}，白菜胜率 {win / 36**n:.2%}")
