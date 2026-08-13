import os
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from langchain_core.output_parsers import JsonOutputParser
#from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

'''prompt = ChatPromptTemplate.from_template(
    """
    Generate 5 interview questions on {topic}.
    """
)

chain = prompt | llm | StrOutputParser()

print(chain.invoke({"topic": "Google"}))'''

'''class Person(BaseModel):
    name: str = Field(description="Person name")
    age: int = Field(description="Person age")
    city: str = Field(description="City")

parser = JsonOutputParser(pydantic_object=Person)

prompt = ChatPromptTemplate.from_template(
    """
    Give information about a person.

    {format_instructions}

    Person: {person}
    """
)

prompt = prompt.partial(
    format_instructions=parser.get_format_instructions()
)
chain = prompt | llm | parser

result = chain.invoke({"person": "Ali"})
print(result)'''