from fastapi import FastAPI, HTTPException, Header

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "it works !"}

@app.get("/secure")
async def secure_endpoint(api_key: str = Header(...)):
    if api_key != "mysecretkey":
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"message": "Welcome to the secure endpoint!"}