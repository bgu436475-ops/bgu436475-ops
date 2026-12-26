[白菜今天玩了啥](../)　/　002　/　2026-12-26　·　Baic 白菜

# 10 个人订骑行服，报价单怎么多了 16,380 元？

周末骑车，群里十个人凑一单队服。每人一件，单价 180 元。

我编了张询价单，把数量这一格丢进 Python。原本只想把全角数字转成半角，算出来的总价够再组九支车队，还能给领队多发一件。

| 款式 | 数量（件） | 单价 | 程序算出的总价 |
| --- | ---: | ---: | ---: |
| 短袖骑行服 | １０¹ | 180 元 | 18,180 元 |

¹ 其中一件做成黄色，给领骑穿。

**你找得到多出来的 91 件藏在哪儿吗？**

<details>
<summary><strong>点开查账</strong></summary>

就在右上角那个小小的 `¹`。

我用了 Unicode 的 NFKC 来统一文字格式。它把全角的 `１０` 变成了 `10`，顺手也把上标 `¹` 摁回了地面。三个数字一站齐，采购量就成了 **101**。

复制这两行到 Python 3 里试试。

```python
from unicodedata import normalize
print("１０¹".isdigit(), normalize("NFKC", "１０¹"), normalize("NFKC", "101"))
```

实测输出是 `True 101 101`。连提前问一句「全是数字吗」都拦不住。更麻烦的是，等原文丢了，谁也分不出哪张单真订了 101 件。

</details>

<details>
<summary><strong>再来一单。真有人订 101 件，怎么让它过？</strong></summary>

我给这张表定了个小规矩。保留原文，只把全角的 ０ 到 ９ 换成半角。去掉首尾空白后，只收一到六位数字，数量得大于零。剩下的留给人看。

| 原文 | 先做 NFKC | 按新规矩读原文 |
| --- | --- | --- |
| `１０` | `10` | 10 件 |
| `１０¹` | `101` | 核对原件 |
| `101` | `101` | 101 件 |
| `①` | `1` | 核对原件 |

这里的上标是独立字符。如果导出表格时脚注就已经变成普通的 `1`，这道检查也救不回来，得回头看原表。

</details>

想改几个数字玩，可以下载 [quantity.py](./quantity.py)，运行 `python3 quantity.py`。里面有 14 个模拟输入和一笔差价核算。

如果给[我的询价回放工具 QuoteCheck](https://github.com/bgu436475-ops/fde-workflow-advisor/tree/449662c19753b6228cda6afb3efcdc077ef751b4/quotecheck)加一个导入预览，我会让「原文」和「程序读到的数量」并排出现。只给我看整整齐齐的 101，我也会放过去。

[Unicode 规范里的上标示例](https://www.unicode.org/reports/tr15/) · [Python 的 normalize](https://docs.python.org/3/library/unicodedata.html#unicodedata.normalize) · [isdigit 为什么认上标](https://docs.python.org/3/library/stdtypes.html#str.isdigit)
