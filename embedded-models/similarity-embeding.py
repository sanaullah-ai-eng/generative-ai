import numpy as np
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

documents = [
    "Ali like the school",
    "i am going to school",
    "you are the man of discipline",
    "sare like the school",
    "i am going to school",
]
query = "ali what like"

embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
doc_embd = np.array(embedding.embed_documents(documents), dtype=np.float32)
query_embd = np.array(embedding.embed_query(query), dtype=np.float32)

doc_norms = np.linalg.norm(doc_embd, axis=1, keepdims=True)
query_norm = np.linalg.norm(query_embd)

result = ((doc_embd @ query_embd) / (doc_norms[:, 0] * query_norm + 1e-12)).reshape(1, -1)
print(result)