from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = GoogleGenerativeAI(model ="gemini-3.5-flash-lite")
chat_history = [

]
while True : 
    user_input= input("User : ")
    chat_history.append(user_input)
    if user_input=="exit":
        break
    else:
        result =  model.invoke(chat_history)
        print("A1 : " , result)
print(chat_history)