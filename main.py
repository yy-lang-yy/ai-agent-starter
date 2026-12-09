"""程序入口：从命令行跟你的 Agent 聊天。

运行方式：
    python main.py

然后输入问题，输入 quit / exit 退出。
"""

from dotenv import load_dotenv

from agent import Agent


def main():
    load_dotenv()  # 读取 .env 里的 API 配置
    bot = Agent()

    print("=" * 50)
    print(" 我的第一个 AI Agent（输入 quit 退出）")
    print("=" * 50)

    while True:
        user_input = input("\n你：").strip()
        if user_input.lower() in ("quit", "exit", "q", "退出"):
            print("再见！")
            break
        if not user_input:
            continue

        print("Agent：")
        try:
            answer = bot.chat(user_input)
            print(answer)
        except Exception as e:
            print(f"出错了：{e}")


if __name__ == "__main__":
    main()
