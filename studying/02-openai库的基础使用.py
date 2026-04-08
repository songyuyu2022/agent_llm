from openai import OpenAI

# 1.获取client对象，openai类对象
client=OpenAI(
    api_key="sk-16e078606f1d4ffc9a32c9c73a89a4df",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# 2.调用模型(response返回值类型为ChatCompletion)
response=client.chat.completions.create(
    model="qwen3-max",
    messages=[
    {"role":"system","content":"你是一个python编程专家，简要回答"},
    {"role":"assistant","content":"好的，我是编程专家，你要问什么？"},
    {"role":"user","content":"输出1-10的数字，使用python代码"}
    ]
)

# 3.处理结果
print(response.choices[0].message.content)