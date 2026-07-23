from flask import Flask,jsonify,request
from agent import ask_agent
from flask_cors import CORS

app=Flask(__name__)
CORS(app)

@app.route("/chat",methods=["POST"])
def chat():
    data=request.get_json()
    question=data["message"]
    answer=ask_agent(question)
    return jsonify(
        {
            "reply":answer
        }
    )

if __name__=="__main__":
    app.run(debug=True)

