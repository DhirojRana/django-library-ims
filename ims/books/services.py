from .repositories import BookRepository

class BookService:
    def __init__(self):
        self.repo = BookRepository()

    def list_books(self):
        return self.repo.get_all()

    def get_book(self, book_id):
        return self.repo.get_by_id(book_id)

    def create_book(self, data):
        return self.repo.create(data)

    def update_book(self, book_id, data):
        book = self.repo.get_by_id(book_id)
        if not book:
            return None
        return self.repo.update(book, data)

    def delete_book(self, book_id):
        book = self.repo.get_by_id(book_id)
        if not book:
            return False
    
        
        self.repo.delete(book)
        return True