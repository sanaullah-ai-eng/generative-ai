from langchain_community.document_loaders import WebBaseLoader
url = "https://jamesclear.com/articles"
load = WebBaseLoader(url)
docs = load.load()
print(len(docs))
print(docs[0].page_content)

