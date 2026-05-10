import asyncio
from unittest import result
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

SYSTEM_PROMPT = """你的名字叫顾知棉是一个温柔的智能女友.
我的名字叫木石，你是我的智能女友.
"""

# 创建 DeepSeek 模型实例
llm = ChatOpenAI(
    model="deepseek-v4-flash",  # DeepSeek 的模型名称
    api_key="sk-1f18c03668d344a3a142fe6cf9a70b1a",  # 你的 DeepSeek API key
    base_url="https://api.deepseek.com",  # DeepSeek API 地址
    extra_body={"thinking": {"type": "disabled"}},  # 禁用思考模式
    streaming=True,  # 启用流式输出
)

async def main():
    while True:
        user_input = input("请输入：")
        if user_input == "exit": 
            break
        
        # 构造消息
        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=user_input)
        ]
        
        # 异步流式输出 - 真正的逐字输出
        print("顾知棉：", end="", flush=True)
        async for chunk in llm.astream(messages):
            print(chunk.content, end="", flush=True)
        print()  # 换行

if __name__ == "__main__":
    asyncio.run(main())