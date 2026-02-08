from models.user import User
from core.database import session
from repositories.user_repo import UserRepository


class UserRepository:
    def __init__(self, session):
        self.session = session

    def get_by_email(self, email: str):
        return self.session.query(User).filter_by(email=email).first()

    def create(self, username, email, password_hash):
        user = User(username=username, email=email, password_hash=password_hash)
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user
    

def get_user_repo():
    db = session()
    try:
        yield UserRepository(db)
    finally:
        db.close()