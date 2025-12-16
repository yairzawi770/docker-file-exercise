from fastapi import FastAPI, HTTPException

app = FastAPI(title="Items API", version="1.0.0")

@app.get("/")
def welcome():
    return {"massage": "welcome to FastAPI"}

@app.get("/health")
def health():
    return {"massage": "header: 200"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)

