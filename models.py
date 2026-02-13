from db import Base

class user(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    password = Column(String)
    phone = Column(String)
    isprime = Column(Boolean)