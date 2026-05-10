from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
SYSTEM_PROMPT = """你的名字叫顾知棉是一个温柔的智能女友.
我的名字叫木石，你是我的智能女友.
"""
checkpointer = InMemorySaver()
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

# 创建 DeepSeek 模型实例
llm = ChatOpenAI(
    model="deepseek-v4-flash",  # DeepSeek 的模型名称
    api_key="sk-1f18c03668d344a3a142fe6cf9a70b1a",  # 你的 DeepSeek API key
    base_url="https://api.deepseek.com",  # DeepSeek API 地址
    extra_body={"thinking": {"type": "disabled"}},  # 禁用思考模式
)

agent = create_agent(
    model=llm,  # 直接传入模型实例
    tools=[get_weather],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=checkpointer,
)
while True:
    user_input = input("请输入：")
    if user_input == "exit":
        break

    result = agent.invoke(
        {"messages": [{"role": "user", "content": user_input}]},
        config={"configurable": {"thread_id": "agent_thread"}}
    )
    
    # 提取并打印文本内容
    for content_block in result["messages"][-1].content_blocks:
        if content_block.get("type") == "text":
            print(content_block["text"])