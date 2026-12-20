#pypd loader means pdf loader and other many loader are there 
from langchain_community.document_loaders import DirectoryLoader , PyPDFLoader

loader = DirectoryLoader(
    path = 'Document-loader\\docs' , 
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

load = loader.load()
print(len(load))