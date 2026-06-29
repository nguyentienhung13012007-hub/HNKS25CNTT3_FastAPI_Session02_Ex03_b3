from fastapi import FastAPI
app=FastAPI()
books=[
    
    {

  "id": 6,

  "title": "FastAPI Basic",

  "author": "Nguyen Van A",

  "category": "web",

  "year": 2023,

  "is_available": True

},{

  "id": 2,

  "title": "FastAPI Basic",

  "author": "Nguyen Van A",

  "category": "web",

  "year": 2024,

  "is_available": True

},{

  "id": 1,

  "title": "FastAPI Basic",

  "author": "Nguyen Van A",

  "category": "web",

  "year": 2022,

  "is_available": False

}
]
@app.get("/books/statistics")
def get_static():
    total_books=0
    available_books=0
    borrowed_books=0
    for book in books:
        total_books+=1
        if book["is_available"]==True:
            available_books+=1
            continue
        else:
            borrowed_books+=1
            continue
            
        
        
    
    return{
        "total_books": total_books,

        "available_books": available_books,

        "borrowed_books": borrowed_books



    }
    
@app.get("/books/categories")
def display_books():
    categories=list()
    for book in books:
        categories.append(book['category'])
    categories=list(set(categories))
    return categories
    
@app.get("/books/latest")
def get_book():
    max_year=max([book.get("year") for book in books])
    list_book=[]
    for book in books:
        if book["year"]==max_year:
           list_book.append(book)
    return list_book