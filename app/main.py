from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class BookResponse(BaseModel):
    id: int
    title: str
    author: str


class BookCreate(BaseModel):
    id: int
    title: str
    author: str


class UpdateBook(BaseModel):
    id: int
    title: str | None = None
    author: str | None = None


books = {}


@app.get("/", status_code=status.HTTP_200_OK)
async def hello_world():
    return {"messsage: ": "hello, world"}


@app.get("/boooks", status_code=status.HTTP_200_OK)
async def get_books():
    return books


@app.post("/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def add_books(book: BookCreate):
    id = book.id
    if id in books:
        raise HTTPException(
            detail="book already exists", status_code=status.HTTP_409_CONFLICT
        )

    else:
        books[id] = book.model_dump(exclude={"id"})
        return book


@app.put("/books", response_model=BookResponse, status_code=status.HTTP_200_OK)
async def update_books(book: BookCreate):
    id = book.id
    if id not in books:
        raise HTTPException(
            detail=f"No book with id : {id}",
            status_code=status.HTTP_404_NOT_FOUND,
        )
    else:
        books[id] = book.model_dump(exclude={"id"})
        return book


@app.patch("/books", response_model=BookResponse, status_code=status.HTTP_200_OK)
async def update_books_partial(content: UpdateBook):
    id = content.id
    if id not in books:
        raise HTTPException(
            detail=f"No book with id : {id}", status_code=status.HTTP_404_NOT_FOUND
        )
    else:
        if content.title:
            books[id]["title"] = content.title
        elif content.author:
            books[id]["author"] = content.author
        return {"id": id, "title": books[id]["title"], "author": books[id]["author"]}


@app.delete("/books", status_code=status.HTTP_200_OK)
async def delete_book(id: int):
    if id not in books:
        raise HTTPException(
            detail=f"No book with id : {id}", status_code=status.HTTP_404_NOT_FOUND
        )
    else:
        del books[id]
