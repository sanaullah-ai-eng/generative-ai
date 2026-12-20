#pypd loader means pdf loader and other many loader are there 
from langchain_community.document_loaders import PyPDFLoader

load = PyPDFLoader("Document-loader\\admit-card-OS.pdf"  )
fload = load.load()
print(fload)