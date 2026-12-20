"""第 0 步只读复核。各视图须同尺度、正交、像素 y 向下。基准线默认用 bbox 底边。

python scripts/check_turnaround.py 对照.json
退出码 0 数值未见冲突，1 有冲突，2 输入错误或不足。所有结果均待人工审稿。
"""
import json
import math
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path


# 对每个视图分别指定画面横向、纵向所量的实体尺寸。
DIMENSIONS = {"front": "宽高", "left": "深高", "right": "深高", "back": "宽高", "top": "宽深"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"JSON 键重复 {key!r}")
        result[key] = value
    return result


def fields(obj, where, allowed):
    if not isinstance(obj, dict):
        raise ValueError(f"{where} 须为对象")
    extra = obj.keys() - allowed
    if extra:
        raise ValueError(f"{where} 含未知字段 {sorted(extra)}")


def number(value, where):
    # JSON 小数用十进制运算，避免差值恰等于容差时出现二进制舍入误报。
    if (type(value) not in (int, Decimal) or not math.isfinite(value)
            or (value and float(value) == 0)):
        raise ValueError(f"{where} 须为可表示的有限数值")
    return value


def coordinates(values, count, where):
    if not isinstance(values, list) or len(values) != count:
        raise ValueError(f"{where} 须为含 {count} 个坐标的数组")
    return [number(n, where) for n in values]


def check_id(name, where):
    if not isinstance(name, str) or not name or name != name.strip() or not name.isprintable():
        raise ValueError(f"{where} 的 ID 须为非空可打印字符串，首尾不能有空白")


def check(data):
    fields(data, "根节点", {"tolerance_px", "views"})
    tolerance = number(data.get("tolerance_px"), "tolerance_px")
    if tolerance < 0:
        raise ValueError("tolerance_px 不能为负数")
    views = data.get("views")
    fields(views, "views", DIMENSIONS.keys())
    if "front" not in views or not ({"left", "right"} & views.keys() and {"back", "top"} & views.keys()):
        raise ValueError("至少需要 front、一个侧视图 left/right，以及 back/top 之一")

    measures, visible = defaultdict(dict), {}
    datums = {}
    conflicts, notes = [], []
    for view, item in views.items():
        fields(item, view, {"bbox", "landmarks", "parts", "baseline_y"})
        x0, y0, x1, y1 = coordinates(item.get("bbox"), 4, f"{view}.bbox")
        if x0 >= x1 or y0 >= y1:
            raise ValueError(f"{view}.bbox 须按 [xmin,ymin,xmax,ymax] 给出正宽高")
        horizontal, vertical = DIMENSIONS[view]
        measures[horizontal][view] = number(x1 - x0, f"{view} 横向跨度")
        measures[vertical][view] = number(y1 - y0, f"{view} 纵向跨度")
        if "baseline_y" in item:
            if view == "top":
                raise ValueError("顶视图不使用高度基准 baseline_y")
            datums[view] = number(item["baseline_y"], f"{view}.baseline_y")

        points = item.get("landmarks", {})
        if not isinstance(points, dict):
            raise ValueError(f"{view}.landmarks 须为对象")
        for name, point in points.items():
            check_id(name, f"{view}.landmarks")
            label = f"{view}.landmarks.{name}"
            x, y = coordinates(point, 2, label)
            if not (x0 <= x <= x1 and y0 <= y <= y1):
                raise ValueError(f"{label} 超出 bbox")
            if view != "top":
                measures[f"标志点 {name} 相对高度"][view] = number(datums.get(view, y1) - y, label)

        if "parts" not in item:
            notes.append(f"{view} 未登记可见件，未参与遮挡核查")
            continue
        parts = item["parts"]
        if not isinstance(parts, list):
            raise ValueError(f"{view}.parts 须为数组")
        for part in parts:
            check_id(part, f"{view}.parts")
        visible[view] = Counter(parts)
        for part, count in visible[view].items():
            if count > 1:
                conflicts.append({"项目": "实体 ID 重复", "视图": view, "ID": part, "次数": count})

    if datums and set(datums) != set(views) - {"top"}:
        raise ValueError("使用自定义基准时，所有非顶视图均须提供 baseline_y")
    if datums:
        for view, base in datums.items():
            box = views[view]["bbox"]
            measures["上缘相对高度"][view] = number(base - box[1], view)
            measures["下缘相对高度"][view] = number(base - box[3], view)
    else:
        notes.append("未指定 baseline_y，非顶视地标按各自外框底边计算，请确认基准一致")
    for label, values in measures.items():
        if len(values) == 1:
            notes.append(f"{label} 仅有一个视图可量，无法交叉核对")
        for (a, first), (b, second) in combinations(values.items(), 2):
            delta = number(abs(first - second), label)
            if delta > tolerance:
                conflicts.append({"项目": label, "视图": [a, b], "差值_px": delta})
    all_parts = set().union(*visible.values())
    for view, parts in visible.items():
        missing = all_parts.difference(parts)
        if missing:
            notes.append(f"{view} 未列出 {sorted(missing)}，请核查遮挡或漏标")
    return {"容差_px": tolerance, "测量_px": measures, "冲突": conflicts, "提醒": notes}


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        if len(sys.argv) != 2:
            raise ValueError("用法为 python scripts/check_turnaround.py 对照.json")
        with Path(sys.argv[1]).open(encoding="utf-8-sig") as source:
            data = json.load(source, object_pairs_hook=unique_object, parse_float=Decimal)
        report = check(data)
        code = 1 if report["冲突"] else 0
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        report, code = {"错误": str(exc)}, 2
    result = {"结论": ("数值未见冲突", "发现冲突", "输入错误或不足")[code],
              "审稿": "待人工审稿", **report}
    print(json.dumps(result, ensure_ascii=False, allow_nan=False, default=float, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
