from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = GoogleGenerativeAI(model ="gemini-3.5-flash-lite")

while True : 
    user_input= input("User : ")
    if user_input=="exit":
        break
    else:
        result =  model.invoke(user_input)
        print("A1 : " , result)
