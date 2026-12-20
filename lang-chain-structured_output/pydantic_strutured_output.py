from pydantic import  BaseModel , Field
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv

##
 #schema for pydantic 
class Student(BaseModel):
    name :  str

new_student= ('name' , 'sana') 
student=Student(*new_student)
print(student)