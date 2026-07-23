# from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

load_dotenv()

def get_weather(city:str):
    """Get the weather of a city"""
    return "sunny" 

def get_location():
    """Get the user location.
    when user asks for a city without specifying its name"""
    return "Rome"

llm=ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    temperature=0.7
)

system_promp="""
Role:You are an helpful weather assistant.
your workflows:
if the user asks about weather without specifying city:
    -you first call get_loaction() to get city of user;
    -then call get_weather(city) to get weather
if he specifies the city
    -then directly call get_weather(city)    
"""


agent=create_agent(
    model=llm,
    tools=[get_weather,get_location],
    system_prompt=system_promp
)

user_input=input("Enter your query : ")
response=agent.invoke(
    {'messages':
     [{'role':'user',
       'content':user_input}]})
print(response['messages'][-1].content)



