from sqlalchemy import *
from .database import Base
class Loan(Base):
    __tablename__='loans'
    id=Column(String(10),primary_key=True)
    gender=Column(String(10))
    married=Column(String(10))
    dependents=Column(String(10))
    education=Column(String(20))
    self_employed=Column(String(10))
    applicant_income=Column(Float)
    coapplicant_income=Column(Float)
    loan_amount=Column(Float)
    loan_amount_term=Column(Float)
    credit_history=Column(Float)
    property_area=Column(String(20))
    loan_status=Column(String(5))
