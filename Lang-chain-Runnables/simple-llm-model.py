from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = GoogleGenerativeAI(model = "gemini-3.5-flash-lite")

prompt = PromptTemplate(
    template='you are personal assistance tell me detail on this {topic}',
    input_variables=['topic']
)

topic = input('Enter you topic.')
parser = StrOutputParser()

result= chain = prompt |  model | parser
result = chain.invoke({"topic": topic})

print(result)
print(type(result))