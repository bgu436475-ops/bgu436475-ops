"""三条虚构的游戏公告。运行 python3 replay.py，无需联网或安装依赖。"""
import sys
from difflib import SequenceMatcher
from itertools import permutations

TITLES = {
    "A": "云朵赛车今日开启国服公测",
    "B": "云朵赛车今日开启国服内测",
    "C": "云朵赛车今日开启日服内测",
}
ORDER = "BAC"  # 从左往右，模拟来源优先级从高到低


def score(left, right):
    return SequenceMatcher(None, left, right).ratio()


def keep(order, titles=TITLES, threshold=0.90):
    """只模拟字符相似度这一关，输入已经排好优先级。"""
    kept = []
    for key in order:
        if all(score(titles[key], titles[k]) < threshold for k in kept):
            kept.append(key)
    return "".join(kept)


def main():
    for x, y in ("AB", "BC", "AC"):
        print(f"{x}{y}  {score(TITLES[x], TITLES[y]):.2%}")
    for omit in ("", *TITLES):
        order = ORDER.replace(omit, "")
        print(f"拿掉 {omit or '无'}  剩下 {order}  保留 {keep(order)}")

    # 三条都在时，检查全部六种优先级。
    for order in permutations(TITLES):
        expected = "B" if order[0] == "B" else "".join(k for k in order if k != "B")
        assert keep(order) == expected
    assert keep("AC") == "AC"
    assert keep("BA") == keep("BC") == "B"

    # 把门槛提高到 95%，再给每条公告加相同前缀。
    prefix = sys.argv[1] if len(sys.argv) > 1 else "周末新游情报速递"
    longer = {k: prefix + v for k, v in TITLES.items()}
    assert keep(ORDER, threshold=0.95) == "BAC"
    if prefix == "周末新游情报速递":
        assert keep(ORDER, longer, 0.95) == "B"
    print(f"加前缀后 AB  {score(longer['A'], longer['B']):.2%}")
    print("95% 门槛下，原版保留", keep(ORDER, threshold=0.95),
          "加前缀后保留", keep(ORDER, longer, 0.95))


if __name__ == "__main__":
    main()
