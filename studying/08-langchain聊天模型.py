from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

model=ChatTongyi(model="qwen3-max")

# 准备消息列表
messages=[
    SystemMessage(content="你是一个边塞诗人"),
    HumanMessage(content="写一首唐诗"),
]

# message的简写形式 ("")
messages=[
    ("system","你是一个边塞诗人"),
    ("human","写一首唐诗"),
    ("ai","****")
]

res=model.stream(input=messages)
# 对于聊天模型，则需要chunk.content以获取内容
for chunk in res:
    print(chunk.content,end="",flush=True)
