from langchain_community.document_loaders import CSVLoader

loader = CSVLoader("C:\\Users\\Venkatasai.Kommu\\Downloads\\Langchain-doc-loaders\\docs\\random.csv")
docs = loader.load()

print(len(docs))
print(docs[0])
print(type(docs[0]))  # class langchain Document