from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
result = embedding.embed_query("who is the prime minister of pakistan")

print("Vector length:", len(result))
print("First 5 values:", result[:5])
print(str(result))