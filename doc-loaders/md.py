from langchain_community.document_loaders import UnstructuredMarkdownLoader

loader = UnstructuredMarkdownLoader("C:\\Users\\Venkatasai.Kommu\\Downloads\\Langchain-doc-loaders\\docs\\example.md")
docs = loader.load()

print(len(docs))
print(docs[0])
print(type(docs[0]))  # class langchain Document    