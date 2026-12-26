# Checks your work step by step. No server needed.
# Run it from this folder:   python check.py
from fastapi.testclient import TestClient


def step(name, test):
    try:
        test()
        print(f"OK     {name}")
    except Exception as error:
        print(f"TO DO  {name}   ({type(error).__name__}: {str(error)[:80]})")


def schemas():
    from app.schemas.book import Book, BookIn
    BookIn(title="Dune", author="Herbert", year=1965)
    assert set(BookIn.model_fields) == {"title", "author", "year"}, "BookIn needs title, author, year"
    assert "id" in Book.model_fields, "Book needs an id"


def utils():
    from app.utils.text import clean_text
    assert clean_text("  Une   si longue lettre ") == "Une si longue lettre", "clean_text must remove the extra spaces"


def services():
    from app.schemas.book import BookIn
    from app.services import book_service as s
    s.reset()
    book = s.add_book(BookIn(title=" Dune ", author="Herbert", year=1965))
    assert book is not None and book.title == "Dune", "add_book must return the new book"
    assert s.add_book(BookIn(title="dune", author="X", year=2000)) is None, "same title twice must give None"
    assert s.get_book(book.id).title == "Dune", "get_book"
    assert len(s.list_books("herbert")) == 1, "list_books by author"
    assert s.delete_book(book.id) is True and s.delete_book(book.id) is False, "delete_book"


def api():
    from app.main import app
    from app.services import book_service
    book_service.reset()
    c = TestClient(app, raise_server_exceptions=False)
    new = {"title": "Dune", "author": "Herbert", "year": 1965}
    r = c.post("/books", json=new)
    assert r.status_code == 201, f"POST /books gave {r.status_code}, expected 201"
    number = r.json()["id"]
    assert c.post("/books", json=new).status_code == 409, "second POST must give 409"
    assert c.post("/books", json={"title": "x"}).status_code == 422, "incomplete body must give 422"
    assert len(c.get("/books").json()) == 3, "GET /books"
    assert c.get(f"/books/{number}").status_code == 200, "GET /books/{id}"
    assert c.get("/books/999").status_code == 404, "unknown id must give 404"
    assert c.delete(f"/books/{number}").status_code == 204, "DELETE must give 204"
    assert c.delete(f"/books/{number}").status_code == 404, "second DELETE must give 404"


step("1. schemas", schemas)
step("2. utils", utils)
step("3. services", services)
step("4-5. router and main", api)

#pip install -r requirements.txt
#python check.py
#python -m uvicorn app.main:app --reload