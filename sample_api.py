from fastapi import FastAPI

app =FastAPI()

@app.get("/test")
def test(request):
    print(request)
