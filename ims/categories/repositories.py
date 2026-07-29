from .models import Category

class CategoryRepository:
    def get_all(self):
        return Category.objects.all()

    def get_by_id(self, category_id):
        return Category.objects.filter(id=category_id).first()

    def create(self, data):
        return Category.objects.create(**data)

    def update(self, category, data):
        for key, value in data.items():
            setattr(category, key, value)
        category.save()
        return category

    def delete(self, category):
        category.delete()