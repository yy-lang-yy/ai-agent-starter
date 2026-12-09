"""示例工具集：Agent 可以调用的函数。

每个工具有两部分：
1. TOOL_SPECS  —— 给大模型看的"说明书"，告诉它这个工具能干什么、需要什么参数。
2. TOOL_IMPL  —— 真正的 Python 函数，Agent 决定调用时由这里执行。
"""

import datetime
import math


# ---------- 1. 工具说明书（OpenAI 兼容格式） ----------
TOOL_SPECS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "计算一个数学表达式，例如 '2+3*4' 或 'sqrt(16)'。",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "要计算的数学表达式",
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "获取当前的日期和时间。当用户问'现在几点'、'今天日期'时使用。",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]


# ---------- 2. 工具的真正实现 ----------
def calculator(expression: str) -> str:
    """计算数学表达式。

    这里用受限的 eval：只开放几个数学函数，不开放 Python 内置函数，
    避免执行危险代码。（正式产品建议用更严格的解析库。）
    """
    safe_globals = {
        "__builtins__": {},
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "pi": math.pi,
    }
    try:
        result = eval(expression, safe_globals)
        return str(result)
    except Exception as e:
        return f"计算出错：{e}"


def get_current_time() -> str:
    """返回当前日期时间字符串。"""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# 工具名 -> 函数 的映射，Agent 根据名字找到对应函数执行
TOOL_IMPL = {
    "calculator": calculator,
    "get_current_time": get_current_time,
}
