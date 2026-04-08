from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi
from openai import models

prompt_template=PromptTemplate.from_template(
    "我的邻居姓{lastname},刚生了{gender},你帮我起个名字，简单回答。"
)

model=Tongyi(model="qwen-max")

# # 调用.format方法注入信息即可
# prompt_text=prompt_template.format(lastname="张",gender="女儿")
#
# model=Tongyi(model="qwen-max")
# res=model.invoke(input=prompt_text)
# print(res)

# 使用chain完善
chain = prompt_template | model    #规定之后则只有prompt_template对象可以加入进来，字符串之类的其他数据类型不可以
# input要求是个字典数据
res=chain.invoke(input={"lastname":"张","gender":"女儿"})
print(res)