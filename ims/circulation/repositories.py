from .models import IssuedBook

class CirculationRepository:
    def get_all(self):
        return IssuedBook.objects.select_related('book', 'member').all()

    def get_by_id(self, record_id):
        return IssuedBook.objects.select_related('book', 'member').filter(id=record_id).first()

    def create(self, data):
        return IssuedBook.objects.create(**data)

    def update(self, record, data):
        for key, value in data.items():
            setattr(record, key, value)
        record.save()
        return record