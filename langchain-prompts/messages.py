from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , AIMessage  , HumanMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model ="gemini-3.5-flash-lite")

messages = [
    SystemMessage(content="you are helpful assistance"),
    HumanMessage(content='what is langchain.')
]

result = model.invoke("messages")
msg = messages.append(AIMessage(content=result.content))
print(msg)
print(messages)