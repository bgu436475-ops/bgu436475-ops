"""同一份模拟询价。只依赖 Python 标准库及带 JSON 函数的 SQLite。"""
import json
import sqlite3

# 刻意保留输入原文。先转成字典会丢掉重复的字段。
A = """[{"id":"B07","text":"车铃 20 个，每个刻上队名。",
"predicted":"draft","expected":"engineer","missing":false,"expired":false,
"custom":true,"custom":false}]"""
B = A.replace('"custom":true,"custom":false', '"custom":false,"custom":true')


class DuplicateKey(ValueError):
    pass


def unique(pairs):
    obj = {}
    for name, value in pairs:
        if name in obj:
            raise DuplicateKey(name)
        obj[name] = value
    return obj


def check(raw):
    """只检查对象里的重名字段，不判断业务内容是否正确。"""
    return json.loads(raw, object_pairs_hook=unique)


def demo():
    db = sqlite3.connect(":memory:")
    try:
        print("SQLite", sqlite3.sqlite_version)
        for name, raw in [("A", A), ("B", B)]:
            sql = "SELECT json_valid(?), json_extract(?, '$[0].custom')"
            valid, value = db.execute(sql, (raw, raw)).fetchone()
            print(name, "json_valid", valid, "SQLite", value,
                  "Python", json.loads(raw)[0]["custom"])
    finally:
        db.close()


def tests():
    cases = [
        (A, "custom"),
        (B, "custom"),
        ('{"custom":true,"custom":true}', "custom"),
        ('{"item":{"custom":false,"custom":true}}', "custom"),
        ('[{"custom":true},{"custom":false}]', None),
        ('{"custom":false,"note":"custom"}', None),
        ('{"custom":true}', None),
    ]
    for raw, expected in cases:
        try:
            result = check(raw)
        except DuplicateKey as error:
            assert expected is not None and error.args == (expected,)
        else:
            assert expected is None and result == json.loads(raw)
    print(f"重名检查通过 {len(cases)} 个用例")


if __name__ == "__main__":
    demo()
    tests()
