from langchain_community.document_loaders import TextLoader

Loader = TextLoader("C:\\Users\\Venkatasai.Kommu\\Downloads\\Langchain-doc-loaders\\docs\\file.txt",encoding="utf-8")
docs=Loader.load()

print("Loaded documents:")
print("---"*30)
print(docs)
print(type(docs))  # class list
print("---"*30)
print(docs[0])

print(type(docs[0]))  # class langchain Document
print("---"*30)
print(docs[0].page_content)
print(docs[0].metadata) # class dict
print(type(docs[0].metadata))

