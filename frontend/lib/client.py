
import requests

history=[]
url="http://127.0.0.1:5002/chat"
while True:
    user_input=input("you : ")
    if(user_input in("exit","bye","clear")):
        break
    history.append({'role':'user','content':user_input})
    response=requests.post(url,json={'messages':history})
    assistant_message=response.json()['message']
    history.append(assistant_message)
    print(assistant_message['content'])
