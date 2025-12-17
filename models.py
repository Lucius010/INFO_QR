from database import db
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID
import uuid

class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    cards = db.relationship('Card', backref='owner', lazy=True, cascade="all, delete-orphan")

class Card(db.Model):
    __tablename__ = 'cards'
    card_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=True)
    
    # Professional Data
    full_name = db.Column(db.String(100), nullable=False)
    job_title = db.Column(db.String(100))
    company = db.Column(db.String(100))
    department = db.Column(db.String(100))
    
    # Contact Data
    phone = db.Column(db.String(20))
    email = db.Column(db.String(255))
    website = db.Column(db.Text)
    location = db.Column(db.String(255))
    bio = db.Column(db.Text)
    
    # Social Media
    linkedin = db.Column(db.Text)
    twitter = db.Column(db.Text)
    github = db.Column(db.Text)
    instagram = db.Column(db.Text)
    
    # System Data
    qr_image_path = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)