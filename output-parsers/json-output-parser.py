from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()
model = GoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me a name and city of a fictional person.\n{format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

chain = template | model | parser

result = chain.invoke({})
print(result)        # dict milega, jaise {'name': '...', 'city': '...'}
print(result["name"])