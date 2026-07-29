from .repositories import CategoryRepository

class CategoryService:
    def __init__(self):
        self.repo = CategoryRepository()

    def list_categories(self):
        return self.repo.get_all()

    def get_category(self, category_id):
        return self.repo.get_by_id(category_id)

    def create_category(self, data):
        return self.repo.create(data)

    def update_category(self, category_id, data):
        category = self.repo.get_by_id(category_id)
        if not category:
            return None
        return self.repo.update(category, data)

    def delete_category(self, category_id):
        category = self.repo.get_by_id(category_id)
        if not category:
            return False
        self.repo.delete(category)
        return True