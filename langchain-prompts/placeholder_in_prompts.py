from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage , AIMessage  , HumanMessage
from langchain_core.prompts import MessagesPlaceholder , ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model ="gemini-3.5-flash-lite")

msg = ChatPromptTemplate( [
    ('system' , ' you are a helpful assistance'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human' , '{query}')]
)

chat_history = [

]


#load chat_history 
with open('langchain-prompts\\text.txt') as f : 
    chat_history.extend(f.readlines())

print(chat_history)
