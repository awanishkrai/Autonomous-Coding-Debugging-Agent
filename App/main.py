from fastapi import FastAPI
app = FastAPI()
data={
    "name":"CodeHelper",
    "version":"1.0.0",
    "description":"A helpful assistant for coding tasks."
}
@app.get("/")
def read_root():
    return