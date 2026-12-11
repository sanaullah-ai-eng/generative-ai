from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = GoogleGenerativeAI(model ="gemini-3.5-flash-lite")

templet1= PromptTemplate(
    template="write a detailed about the{Topic}" , 
    input_variables=['Topic']
)

parser = StrOutputParser()
templet2= PromptTemplate(
    template="write a detailed summary on the{text}" , 
    input_variables=['text']
)

# (lambda x: {"text": x})   # string ko dict mein badal diya we can also use this if any error 

chain = templet1 | model | parser | templet2 |model | parser
result = chain.invoke({'Topic': 'blackhole'})
print(result)