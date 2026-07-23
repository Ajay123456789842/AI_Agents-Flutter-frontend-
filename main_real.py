# from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
import os
import requests
#from langgraph.checkpoint.memory import InMemorySaver
#from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.checkpoint.postgres import PostgresSaver

load_dotenv()
DB_CONN=os.getenv("SUPABASE_DB_URI")

def get_weather(city:str):
    """Get the weather of a city"""
    api_key=os.getenv('OPENWEATHER_API_KEY')
    base_url="https://api.openweathermap.org/data/2.5/weather"
    params={
        'q':city,
        'appid':api_key,
        'units':'metric'
    }
    response=requests.get(base_url,params=params)
    data=response.json()
    temp_cel=data['main']['temp']
    temp_frht=temp_cel *5/9+32
    return data,{'temp_farenheit':temp_frht}

def get_location():
    """Get the user location.
    when user asks for a city without specifying its name"""
    response=requests.get('http://ip-api.com/json/')
    data=response.json()
    city=data['city']
    country=data['regionName']
    return F"{city},{country}"

llm=ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    temperature=0.7,
     google_api_key="GOOGLE_API_KEY"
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

with PostgresSaver.from_conn_string(DB_CONN) as checkpointer:
    checkpointer.setup()
    agent=create_agent(
        model=llm,
        tools=[get_weather,get_location],
        system_prompt=system_promp,
        checkpointer=checkpointer
    )

    while True:
        if __name__ == "__main__":
                user_input=input("Enter your query : ")
                if user_input in("bye","exit","quit"):
                    break
                response=agent.invoke(
                    {'messages':
                    [{'role':'user',
                    'content':user_input}]},
                    {"configurable":{"thread_id":"1"}})
                for i in response['messages']:
                     if(i.type=='human'):
                        print("you : ",i.content)
                     if(i.type=='ai'):
                          print("Agent : ",i.content)   
                print(response['messages'][-1].content)


