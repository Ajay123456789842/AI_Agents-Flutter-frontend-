from flask import Flask,request,jsonify
from langchain.chat_models import init_chat_model

app=Flask(__name__)

llm=init_chat_model(
    model='llama3.2:1b',
    model_provider="ollama"
)

@app.route(rule='/chat',methods=['POST'])
def chat():
    data=request.get_json()
    question=data['messages']
    response=llm.invoke(question)
    return jsonify({
        'message':{'role':'assistant','content':response.content}
    })

if __name__=="__main__":
    app.run(debug=True,port=5002)    
