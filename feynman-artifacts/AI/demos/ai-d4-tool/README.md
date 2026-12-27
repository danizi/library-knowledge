# D4

```bash
cd /Users/a1234/xiaomin/library-feynman-artifacts/feynman-artifacts/AI/demos/ai-d4-tool
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install openai
export DEEPSEEK_API_KEY="你的密钥"
python3 read_tool.py
```

做完标准：先看到 `read_note`，再看到笔记原文，再看到最终回答。

出处：https://api-docs.deepseek.com/zh-cn/guides/tool_calls
