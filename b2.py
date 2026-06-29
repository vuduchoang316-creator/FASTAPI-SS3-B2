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
    },
    {
    "id": 2,
    "title": "Web API Design",
    "author": "Tran Van B",
    "category": "web",
    "year": 2021,
    "is_available": False
    }
]
@app.get('/')
def get_root():
    return {
        "Message":"Xin chao"
    }

@app.get('/books/available')
def get_available():
    books_available = [book for book in books if book['is_available'] == True ]
    return {
        "status":"success",
        "message":"Danh sach sach co san",
        "data":books_available
    }


@app.get('/books/borrowed')
def get_borrowed():
    books_borrowed = [book for book in books if book['is_available'] == False]
    return {
        "status":"success",
        "message":"Danh sach sach co san",
        "data":books_borrowed
    }