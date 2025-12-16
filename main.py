from openai import OpenAI
from env import OPENAIAPIKEY
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
from prompt import systemprompt

app = FastAPI()
client = OpenAI(api_key=OPENAIAPIKEY)

class callOpenai(BaseModel):
    conversation: list

def modelApiCall(conversation:list):
    conversation.insert(0,systemprompt)
    print(conversation)
    output = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=1024,
        temperature=0,
        messages=conversation
    )
    return output.choices[0].message.content

@app.post("/chat")
def chatRoute(query:callOpenai):
    try:
        output = modelApiCall(query.conversation)
        return {
            "success" : 1,
            "response" : output
        }
    except Exception as e:
        return {
            "success" : 0,
            "response" : e
        }
    
if __name__ == "__main__":
    uvicorn.run("main:app",host="0.0.0.0",port=8000,reload=True)