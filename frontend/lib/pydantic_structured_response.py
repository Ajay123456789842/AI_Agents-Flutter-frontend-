from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from pydantic import BaseModel,Field
from typing import List

#this one is for structering the user input before passing to llm usig
#pydantic

#so we write these model classes with the help of pydantic and how we
#want our data to look like
class Receipe(BaseModel):
    receipe_name : str=Field(description="Name of receipe")
    description : str=Field(description="summary of the preparation of that receipe")
    estimated_time : str=Field(description="Estimated time for the receipe preparation")


class Response(BaseModel):
    ingredients : List[str]=Field(description="List of ingredients required for preparation")
    receipe : List[Receipe]=Field(description="List of 3 receipes prepared from ingredients")

load_dotenv()


system_promp="""
you are an helpful chef.And you have list of ingredients
from that you have to prepare 3 receipes   
"""

llm=init_chat_model(
    model='llama3.2:1b',
    model_provider='ollama'
)
message= [
         {'role':'system','content':system_promp},
         {'role':'user','content':'I Have rice,onion,chicken,oil,tomatoes,butter,chapathi'},
        ]

structuered_output=llm.with_structured_output(Response)

response=structuered_output.invoke(message)
print(response.model_dump())



