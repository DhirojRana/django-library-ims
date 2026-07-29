from .models import Author

class AuthorRepository:
    def get_all(self):
        return Author.objects.all()
    
    def get_by_id(self, author_id):
        return Author.objects.filter(id=author_id).first()
    
    def create(self,data):
        return Author.objects.create(**data)
    
    def update(self, author, data):
        for key, value in data.items():
            setattr(author,key,value)
        author.save()
        return author
    
    def delete(self,author):
        author.delete()