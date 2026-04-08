from langchain_community.llms.tongyi import Tongyi
# qwen-max是大语言模型，qwen3-max是聊天模型
model=Tongyi(model="qwen-max")

res=model.invoke(input="你是谁？")

print(res)
 