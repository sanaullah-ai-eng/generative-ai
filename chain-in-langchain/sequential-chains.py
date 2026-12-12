from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template="Give me details about {topic}",
    input_variables=["topic"],
)

prompt1 = PromptTemplate(
    template="Extract 5 important point {parser}",
    input_variables=["parser"],
)

model = GoogleGenerativeAI(model ="gemini-3.5-flash-lite")
parser = StrOutputParser()


chain = prompt | model | parser | prompt1 | model | parser


result = chain.invoke({'topic' : 'langchain'})

print(result)