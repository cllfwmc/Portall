from utils.database.db import db
from flask_login import UserMixin

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)
    # 可扩展字段：email, is_active, roles 等

    def __repr__(self):
        return f'<User {self.username}>'

    # UserMixin 已实现 is_authenticated, is_active, is_anonymous, get_id
