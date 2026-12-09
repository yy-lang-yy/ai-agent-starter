"""Agent 核心逻辑：一个最小的「思考 -> 调用工具 -> 再思考」循环。

流程（这就是所谓 Agent 与普通聊天机器人的区别）：
  1. 把你的问题和工具说明书一起交给大模型
  2. 大模型决定：直接回答，还是先调用某个工具
  3. 如果要调用工具 -> 本地执行工具，把结果再交给大模型
  4. 大模型根据工具结果给出最终回答
"""

import json
import os

from openai import OpenAI

from tools import TOOL_IMPL, TOOL_SPECS


class Agent:
    def __init__(self):
        # 兼容 OpenAI 接口的客户端：可接 OpenAI / DeepSeek / 通义 / 本地模型等
        # 只需在 .env 里改 BASE_URL 和 MODEL 即可切换服务商
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY", "sk-demo"),
            base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        )
        self.model = os.getenv("MODEL", "gpt-4o-mini")
        self.messages = [
            {
                "role": "system",
                "content": "你是一个乐于助人的智能助手。需要计算或查询时间时，请调用提供的工具。",
            }
        ]

    def chat(self, user_input: str, max_rounds: int = 8) -> str:
        """跟 Agent 对话一轮，返回它的最终回答。"""
        self.messages.append({"role": "user", "content": user_input})

        for _ in range(max_rounds):
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages,
                tools=TOOL_SPECS,
                tool_choice="auto",
            )
            msg = response.choices[0].message
            self.messages.append(msg)

            # 大模型没有要求调用工具 -> 说明它已经想好答案了，直接返回
            if not msg.tool_calls:
                return msg.content or ""

            # 否则：执行它请求的每一个工具，并把结果喂回去
            for call in msg.tool_calls:
                name = call.function.name
                args = json.loads(call.function.arguments or "{}")
                print(f"  [调用工具] {name}({args})")
                tool_fn = TOOL_IMPL.get(name)
                if tool_fn is None:
                    result = f"未知工具：{name}"
                else:
                    result = tool_fn(**args)
                self.messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": str(result),
                    }
                )

        return "（已达到最大循环次数，未得到最终答案）"
