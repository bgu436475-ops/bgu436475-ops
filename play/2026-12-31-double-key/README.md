[白菜今天玩了啥](../)　/　007　/　2026-12-31　·　Baic 白菜

# 同一张车铃订单，怎么一个说要定制，一个说不用？

> 车铃 20 个，每个刻上队名。

我给骑行队编了两张询价单，原话都是上面这句。假设刻字要找技术核价，普通车铃才可以直接出报价草稿。

填「是否定制」那一栏时，我故意手抖了一下。

```text
A    "custom": true,  "custom": false
B    "custom": false, "custom": true
```

`true` 是要定制，`false` 是不用。**如果你想让我的询价工具 QuoteCheck 把单子交给技术，你递哪张？**

<details>
<summary>递 A，先写了要定制</summary>

QuoteCheck 把它留在了**报价草稿**。可我把同一份原文交给 SQLite 查，查出来偏偏是「要定制」。

</details>

<details>
<summary>递 B，最后写了要定制</summary>

**这张转给了技术。** 但把它交给 SQLite 查，又变成了「不用定制」。换个顺序，两个工具还是没商量好。

</details>

<details>
<summary>两张都退回去，让填单的人再写一遍</summary>

这是我想给导入环节加的规矩。哪怕写了两个「是」，我也想知道为什么一张单上会有两个答案。

但我试了下 SQLite 的 `json_valid`，两张都返回了 `1`。光问「格式对不对」，它俩都能过。

</details>

### 把单子倒回去看看

我在本地跑了 [QuoteCheck 命令行版](https://github.com/bgu436475-ops/fde-workflow-advisor/blob/449662c19753b6228cda6afb3efcdc077ef751b4/quotecheck/cli.js#L28)。两次都把模拟的模型建议固定成「报价草稿」，资料齐，价目表有效。只交换上面两个字段的顺序。

| 原文 | SQLite 查到的定制项 | QuoteCheck 读到的定制项 | 最后去哪儿 |
| --- | --- | --- | --- |
| A | 是 | 否 | 报价草稿 |
| B | 否 | 是 | 技术核价 |

这次 SQLite 的 `json_extract` 取了第一个值。QuoteCheck 用 `JSON.parse`，只留下最后一个。等[分单规则](https://github.com/bgu436475-ops/fde-workflow-advisor/blob/449662c19753b6228cda6afb3efcdc077ef751b4/quotecheck/engine.js#L26-L32)接手，两个答案已经变成了一个，连「填了两遍」这件事都看不到了。

[JSON 规范](https://www.rfc-editor.org/rfc/rfc8259.html#section-4)建议同一个对象里的名字要唯一，遇上重名，各家处理方式可能不同。

你也可以拿 Python 试一下。把两次打印的结果对着看。

```python
import json
s = '{"custom":true,"custom":false}'
print(json.loads(s))
print(json.loads(s, object_pairs_hook=list))
```

第一行只剩 `{'custom': False}`。第二行能看见 `[('custom', True), ('custom', False)]`。

所以我把检查放在读原文这一步。[check.py](./check.py) 会拦住同一张单里的两个 `custom`，也会放过两张单各写一次的情况。要是上游先把 A 读成字典再转发，那句「要定制」就只能回原单找了。

---

实测用 Node.js 24.24.0、SQLite 3.55.0 和 Python 3.12.16。SQLite 只用来做对照，重名检查是独立样例，没改 QuoteCheck。如果你的 Python 自带的 SQLite 支持 JSON 函数，运行 `python3 check.py` 可以复现 SQLite 和 Python 的读数，再跑 7 个检查用例。

[SQLite 的 json_extract](https://www.sqlite.org/json1.html#the_json_extract_function) · [Python 如何处理重名](https://docs.python.org/3/library/json.html#repeated-names-within-an-object)

<details>
<summary>也想看 QuoteCheck 怎么分单？</summary>

把 `check.py` 下载到一个空目录。另备一份[本次使用的 QuoteCheck 源码](https://github.com/bgu436475-ops/fde-workflow-advisor/tree/449662c19753b6228cda6afb3efcdc077ef751b4/quotecheck)，把其中的 `cli.js`、`engine.js`、`cases.js` 放进这个目录下的 `quotecheck/`。看过源码后，在 `check.py` 所在目录运行下面两行。

```sh
python3 -c 'from check import A; print(A)' | node quotecheck/cli.js -
python3 -c 'from check import B; print(B)' | node quotecheck/cli.js -
```

看「加规则后」那行，A 仍然误放 1 条，B 误放 0 条。

</details>
