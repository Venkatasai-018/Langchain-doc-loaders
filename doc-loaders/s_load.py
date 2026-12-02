# from langchain_community.document_loaders import TextLoader

# loader = TextLoader("C:\\Users\\Venkatasai.Kommu\\Downloads\\Langchain-doc-loaders\\docs\\user.py")

# docs = loader.load()

# print(docs[0].page_content)


# ideal one

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

loader = TextLoader("C:\\Users\\Venkatasai.Kommu\\Downloads\\Langchain-doc-loaders\\docs\\user.py")
documents = loader.load()

python_splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=200,
    chunk_overlap=20
)

chunks = python_splitter.split_documents(documents)

for chunk in chunks:
    print(chunk.page_content)
    print("-" * 50)