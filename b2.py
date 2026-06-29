from fastapi import FastAPI

app = FastAPI()

books = [
  {
    "id": 1,
    "title": "Python Basic",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2022,
    "is_available": True
  }
]

@app.get("/books/available")
def get_available_books():
    result = []
    for b in books:
        if b["is_available"] == True:
            result.append(b)
    return result

@app.get("/books/borrowed")
def get_borrowed_books():
    result = []
    for b in books:
        if b["is_available"] == False:
            result.append(b)
        return result
