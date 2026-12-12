from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template="Give me details about {topic}",
    input_variables=["topic"],
)

model = GoogleGenerativeAI(model ="gemini-3.5-flash-lite")
parser = StrOutputParser()
chain = prompt | model | parser
result = chain.invoke({'topic' : 'langchain'})

print(result)

# chain.print_graph().print_ascii()  gave us the graph of the working of the chain 
