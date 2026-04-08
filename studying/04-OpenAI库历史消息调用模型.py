from openai import OpenAI

# 1.获取client对象，openai类对象
client=OpenAI(
    # api_key="sk-16e078606f1d4ffc9a32c9c73a89a4df",（已经在环境变量中设置）
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# 2.调用模型(response返回值类型为ChatCompletion)
response=client.chat.completions.create(
    model="qwen3-max",
    messages=[
    {"role":"system","content":"你是一个python编程专家，回答非常简洁"},  #话多的话消耗token多
    {"role":"user","content":"小明有2条狗"},
    {"role": "assistant", "content": "好的"},
    {"role":"user","content":"小红有3只猫"},
    {"role":"assistant","content":"好的"},
    {"role":"user","content":"总共几只宠物？"}
    ],
    stream=True
)

# 3.处理结果
# print(response.choices[0].message.content)
for chunk in response:
    print(chunk.choices[0].delta.content,
          end=" ",      #流式输出的每一段以空格分隔
          flush=True    #立刻刷新缓存区
          )