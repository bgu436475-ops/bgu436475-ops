"""跨年打卡实验。输入为模拟的上海本地日期，不涉及时间戳转换。"""
from collections import Counter
from datetime import date, timedelta


def mixed(day):
    # 故意把公历年和 ISO 周号拼在一起，复现错误。
    return day.year, day.isocalendar()[1]


def fixed(day):
    return day.isocalendar()[:2]


def monday(day):
    return day - timedelta(days=day.weekday())


def label(key):
    year, week = key
    return f"{year}-W{week:02d}"


def demo():
    a, b = date(2025, 1, 1), date(2025, 12, 31)
    c, d = date(2026, 12, 30), date(2027, 1, 1)
    assert (b - a).days == 364 and (d - c).days == 2
    assert mixed(a) == mixed(b) and fixed(a) != fixed(b)
    assert mixed(c) != mixed(d) and fixed(c) == fixed(d)
    for pair in [(a, b), (c, d)]:
        for key in (mixed, fixed):
            counts = Counter(label(key(day)) for day in pair)
            print(key.__name__, dict(counts), "达标" if max(counts.values()) >= 2 else "未达标")
        print("对应周一", *(monday(day) for day in pair))


def audit():
    # 用周一的日期独立分组，检查一周只对应一个标签，标签也只对应一周。
    start, stop = date(2000, 1, 1), date(2400, 1, 1)
    total = (stop - start).days
    by_monday, by_label = {}, {}
    mismatches = 0
    for i in range(total):
        day = start + timedelta(days=i)
        anchor, key = monday(day), fixed(day)
        assert by_monday.setdefault(anchor, key) == key
        assert by_label.setdefault(key, anchor) == anchor
        assert (anchor + timedelta(days=3)).year == key[0]
        mismatches += mixed(day) != key
    assert (total, mismatches) == (146097, 687)
    print(f"2000–2399 年共 {total} 天，混用年份会贴错 {mismatches} 个日期的周标签")


if __name__ == "__main__":
    demo()
    audit()
