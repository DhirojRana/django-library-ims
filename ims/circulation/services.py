from datetime import date
from .repositories import CirculationRepository
from books.repositories import BookRepository
from members.repositories import MemberRepository
from members.models import Member

class CirculationService:
    def __init__(self):
        self.repo = CirculationRepository()
        self.book_repo = BookRepository()
        self.member_repo = MemberRepository()

    def list_records(self):
        return self.repo.get_all()

    def get_record(self, record_id):
        return self.repo.get_by_id(record_id)

    def issue_book(self, book_id, member_id):
        book = self.book_repo.get_by_id(book_id)
        if not book:
            return {"error": "Book not found"}, 404

        member = self.member_repo.get_by_id(member_id)
        if not member:
            return {"error": "Member not found"}, 404

        if book.quantity <= 0:
            return {"error": "No copies available"}, 400
        
        if member.status == 'inactive':
            return {"error": "User's status is inactive"}, 400

        self.book_repo.decrease_quantity(book)

        record = self.repo.create({
            "book": book,
            "member": member,
            "issue_date": date.today(),
            "status": "issued",
        })
        return record, 201
    
    def get_records_for_user(self, user):
        member = Member.objects.filter(user=user).first()
        if not member:
            return []
        return self.repo.get_all().filter(member=member)

    def return_book(self, issued_book_id):
        record = self.repo.get_by_id(issued_book_id)
        if not record:
            return {"error": "Issued record not found"}, 404

        if record.status == "returned":
            return {"error": "This book was already returned"}, 400

        self.book_repo.increase_quantity(record.book)

        updated_record = self.repo.update(record, {
            "status": "returned",
            "return_date": date.today(),
        })
        return updated_record, 200