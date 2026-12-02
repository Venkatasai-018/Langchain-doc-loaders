from langchain_community.document_loaders import PyPDFLoader

path ="C:\\Users\\Venkatasai.Kommu\\Downloads\\KBS-KSA.CAS.AutoMapper.Job-report.pdf"
loader=PyPDFLoader(path)

docs=loader.load()

print("Loaded documents:")
print("---"*30)
print(docs)
print(type(docs))  # class list
print("---"*30)
print(docs[0])
print(type(docs[0]))  # class langchain Document
print("---"*30)
# print(docs[0].page_content)
print(docs[0].metadata) # class dict
print(type(docs[0].metadata))