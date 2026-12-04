from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
model = GoogleGenerativeAI(model ="gemini-3.5-flash-lite")
result =model.invoke("who is the prime minister of pakistan")
print(result)