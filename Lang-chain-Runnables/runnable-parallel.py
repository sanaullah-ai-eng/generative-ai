
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()

model = GoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt = PromptTemplate(
    template="Write a one-line joke about {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Tell me in detail about {topic}",
    input_variables=["topic"]
)

parser = StrOutputParser()

chain = RunnableParallel({
    "oneline": RunnableSequence(prompt | model | parser),
    "detail": RunnableSequence(prompt2 | model | parser)
})

result = chain.invoke({"topic": "book"})

print(result)
print(type(result))
