"""在两张纯色背景上给 256 种不透明灰色准星打分。只用 Python 3 标准库。"""


def luminance(gray):
    # sRGB 灰色的三个通道相等，线性化后加权求和仍是同一个值。
    x = gray / 255
    return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4


def contrast(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


def score(gray):
    return min(contrast(gray, 0), contrast(gray, 255))


if __name__ == "__main__":
    winner = max(range(256), key=score)
    print("灰阶  色号     黑底   白底   较低值")
    for n in (128, winner - 1, winner, winner + 1):
        print(f"{n:3}   #{n:02X}{n:02X}{n:02X}  {contrast(n, 0):.3f}  "
              f"{contrast(n, 255):.3f}  {score(n):.3f}")
    print(f"换上同色墙后，冠军的对比度为 {contrast(winner, winner):.0f}:1")
