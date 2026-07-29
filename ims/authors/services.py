from .repositories import AuthorRepository

class AuthorService:
    def __init__(self):
        self.repo = AuthorRepository()

    def list_authors(self):
        return self.repo.get_all()

    def get_author(self, author_id):
        return self.repo.get_by_id(author_id)

    def create_author(self, data):
        return self.repo.create(data)

    def update_author(self, author_id, data):
        author = self.repo.get_by_id(author_id)
        if not author:
            return None
        return self.repo.update(author, data)

    def delete_author(self, author_id):
        author = self.repo.get_by_id(author_id)
        if not author:
            return False
        self.repo.delete(author)
        return True