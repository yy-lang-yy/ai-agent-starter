# 我的第一个 AI Agent

一个**开箱即用、全中文注释**的 Python 智能体（Agent）入门模板。

它不是简单的聊天机器人：它会**自己判断要不要调用工具**（比如算数学、查时间），拿到工具结果后再组织答案——这就是 Agent 的核心思想。

## 项目结构

| 文件 | 作用 |
|------|------|
| `main.py` | 程序入口，命令行聊天界面 |
| `agent.py` | Agent 大脑：「思考 → 调用工具 → 再思考」的循环 |
| `tools.py` | 工具箱：目前有计算器、查时间两个示例工具 |
| `.env.example` | API 配置模板（复制成 `.env` 使用） |
| `requirements.txt` | 依赖清单 |

## 三步跑起来

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 配置 API
把 `.env.example` 复制一份，改名为 `.env`，填入你的密钥：

```
OPENAI_API_KEY=你的API密钥
OPENAI_BASE_URL=https://api.openai.com/v1
MODEL=gpt-4o-mini
```

> 没有 OpenAI 账号也能用。用 DeepSeek 的话改成：
> ```
> OPENAI_BASE_URL=https://api.deepseek.com
> MODEL=deepseek-chat
> ```

### 3. 运行
```bash
python main.py
```

试试输入：
- `算一下 (12+8)*3 等于多少` → Agent 会调用计算器
- `现在几点了？` → Agent 会调用查时间工具

## 怎么加自己的工具？

在 `tools.py` 里做两件事：

1. 写一个 Python 函数（真正干活的代码）
2. 在 `TOOL_SPECS` 里加一段说明（告诉大模型这个工具怎么用）
3. 在 `TOOL_IMPL` 里把工具名映射到你的函数

就这么简单，Agent 会自动学会使用新工具。

## 用到的技术

- **OpenAI 兼容接口**：换服务商不用改代码，只改 `.env`
- **Function Calling（工具调用）**：让大模型能调用外部函数的机制
