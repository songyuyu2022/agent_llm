from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import FewShotPromptTemplate
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi

# 创建所需要的解析器
str_parser = StrOutputParser()
json_parser = JsonOutputParser()

# 创建模型
model = ChatTongyi(model="qwen3-max")

# 第一个提示词模板
first_prompt = PromptTemplate.from_template(
    "我的邻居姓：{lastname}，刚生了个{gender}，请帮忙起名字，仅回复我姓名，并封装为JSON格式给我，key是name，value是你起的名字。"
)

second_prompt = PromptTemplate.from_template(
    "姓名：{name}，请帮我解析含义。"
)

# 构建链
chain = first_prompt | model | json_parser | second_prompt | model | str_parser

res = chain.stream({"lastname":"张","gender":"女儿"})

for chunk in res:
    print(chunk,end="",flush=True)