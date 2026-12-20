from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
documents = [
    ' Ali like the school ' , 
    ' i am going to school ', 
    ' you are the man of discipline ',
     ' Ali like the school ' , 
        ' i am going to school '

]
embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
result = embedding.embed_documents(documents)


print(str(result))
print("vector length " , len(result))