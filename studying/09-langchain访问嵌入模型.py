from langchain_community.embeddings import DashScopeEmbeddings

# 创建模型对象,不传model默认使用 text-embeddings-v1(1536维)
model = DashScopeEmbeddings()

# 不使用invoke、stream，使用embed_query和embed_documents
# print(model.embed_query("我喜欢你"))
print(model.embed_documents(["我喜欢你","I love you"]))