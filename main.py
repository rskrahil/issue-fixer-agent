from fastapi import FastAPI,Request

app=FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello, issue-fixer-agent is ready to help"}
    
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/webhook/github")
async def github_webhook(payload: dict):
    print("webhook recieved:",
          payload.get("action"),
          payload.get("issue",{}).get("title"))
    return {"recived": True}