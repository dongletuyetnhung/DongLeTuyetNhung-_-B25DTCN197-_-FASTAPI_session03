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

@app.get("/available")
def get_books() :
    for values in books :
        if values["is_available"] == True :
            return values 
@app.get("/borrowed")
def get_books() :
    for values in books :
        if values["is_available"] == False :
            return values 
        
    
