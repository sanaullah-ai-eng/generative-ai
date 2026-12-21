from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import  DirectoryLoader , PyPDFLoader

loader = PyPDFLoader(r"Text-splitting\Assignment # 3 ADBMS.pdf")
documents = loader.load()


splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap= 0,
    separator='',
)
docs = splitter.split_documents(documents)
print(docs)
print(len(docs))
print(docs[0].page_content)