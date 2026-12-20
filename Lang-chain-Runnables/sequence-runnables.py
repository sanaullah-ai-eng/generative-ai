from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

load_dotenv()
model = GoogleGenerativeAI(model = "gemini-3.5-flash-lite")

prompt = PromptTemplate(
    template='write the 1 line joke about the  {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='tell me detail of this {text}',
    input_variables=['text']
)
parser = StrOutputParser()

chain =RunnableSequence(prompt |  model | parser | prompt2  | model | parser)
result = chain.invoke({"topic": "book"})

print(result)
print(type(result))