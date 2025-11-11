from sqlalchemy import create_engine, MetaData
import os

DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///./contacts.db')

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if 'sqlite' in DATABASE_URL else {})
metadata = MetaData()
