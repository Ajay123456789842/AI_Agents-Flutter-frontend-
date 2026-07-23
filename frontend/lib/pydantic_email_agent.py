from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from pydantic import BaseModel,Field


class EmailResponse(BaseModel):
    """response after sending an email"""    
    recepient : str=Field(description="who receives this mail")
    sender : str=Field(description="who sends this mail")
    subject : str=Field(description="subject for the email")
    body : str=Field(description="Body for the email")
    summary : str=Field(description="summary of the mail")
    status : str=Field(description="status of the email (failed/sent)")


def send_email(email_sender:str,recepient:str):
    """send an email"""
    #code to send email
    print("sending email")
    return F"Email sent to {recepient} from {email_sender}"

llm=init_chat_model(
    model='llama3.2:1b',
    model_provider='ollama'
)

system_promp="""
Role:My name is Ajay email is Ajay@gmail.com.You are an email assistant.
your workflows:
-you want to help me with my office tasks
-need to send an email to someone about something
-need to specify email subject,body 
"""


agent=create_agent(
    model=llm,
    tools=[send_email],
    system_prompt=system_promp,
    response_format=EmailResponse
)

user_input=input("Enter your query : ")
response=agent.invoke(
    {'messages':
     [{'role':'user',
       'content':user_input}]})

print(response['messages'][-1].content)



