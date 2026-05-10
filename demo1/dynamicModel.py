from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call, ModelRequest, ModelResponse


basic_model =ChatOpenAI(
    model_name="xiaomi/mimo-v2.5",  # 替换为你申请的具体模型名称，如 mimo-v1 等
    openai_api_key="tp-cm99uftcvmlbtpb7174u8or8g8xmk1rl7h5uk89g9uqavs72",
    openai_api_base="https://token-plan-cn.xiaomimimo.com/v1", # MIMO API 的基础地址
    temperature=0.7
)
advanced_model = ChatOpenAI(
    model="deepseek-v4-flash",  # DeepSeek 的模型名称
    api_key="sk-1f18c03668d344a3a142fe6cf9a70b1a",  # 你的 DeepSeek API key
    base_url="https://api.deepseek.com",  # DeepSeek API 地址
    extra_body={"thinking": {"type": "disabled"}},  # 禁用思考模式
)

@wrap_model_call
def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    """Choose model based on conversation complexity."""
    message_count = len(request.state["messages"])

    if message_count > 10:
        # Use an advanced model for longer conversations
        model = advanced_model
    else:
        model = basic_model

    return handler(request.override(model=model))

agent = create_agent(
    model=basic_model,  # Default model
    tools=tools,
    middleware=[dynamic_model_selection]
)