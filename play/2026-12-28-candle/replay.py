"""两份模拟成交记录，每 250 毫秒一笔，每笔一份。只用 Python 标准库。"""

# 每行 10 秒的起点，末尾另加收盘价。第 27 秒从 100 走到 102。
LEVELS = [
    100, 101, 100,  99, 100,  99,  98,  99, 100,  99,
    100, 101, 102, 101, 102, 103, 102, 101, 100, 101,
    100,  99, 100,  99,  98,  99, 101, 100, 102, 101,
    102, 101, 100,  99, 100,  99,  98,  97,  98,  99,
     98,  99, 100, 101, 100, 101, 102, 101, 100,  99,
    100, 101, 100, 101, 102, 103, 102, 101, 102, 101,
    102,
]


def tape(first, second):
    prices = []
    for sec, (start, end) in enumerate(zip(LEVELS, LEVELS[1:])):
        middle = (first, second) if sec == 27 else (start + 1, start - 1)
        prices.extend([start, *middle, end])
    return prices


def bars(prices, ms):
    """窗口从 0 毫秒起算，左闭右开。最后一项为成交量。"""
    if ms <= 0 or ms % 250 or (len(prices) * 250) % ms:
        raise ValueError("周期要是 250 毫秒的整倍数，而且正好分完整段数据")
    n = ms // 250
    for i in range(0, len(prices), n):
        part = prices[i:i+n]
        yield part[0], max(part), min(part), part[-1], len(part)


def bells(prices):
    return [(i * 250, v) for i, v in enumerate(prices) if v >= 105 or v <= 95]


def main():
    a, b = tape(106, 94), tape(94, 106)
    assert len(a) == len(b) == 240
    assert [i * 250 for i, (x, y) in enumerate(zip(a, b)) if x != y] == [27250, 27500]
    assert bells(a) == [(27250, 106), (27500, 94)]
    assert bells(b) == [(27250, 94), (27500, 106)]
    print("触发记录（毫秒，价格）", "A", bells(a), "B", bells(b))
    assert list(bars(a, 60000)) == [(100, 106, 94, 102, 240)]
    for ms, expected in [(60000, 0), (10000, 0), (1000, 0), (500, 2), (250, 2)]:
        left, right = list(bars(a, ms)), list(bars(b, ms))
        changes = [i * ms for i, (x, y) in enumerate(zip(left, right)) if x != y]
        assert len(changes) == expected
        print(f"{ms:5} ms 共 {len(left):3} 根，不同 {len(changes)} 根", changes)


if __name__ == "__main__":
    main()
