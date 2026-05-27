from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from app.database import engine, Base, SessionLocal
from app.models import Loan
from app.schemas import LoanSchema

app = FastAPI(title="Loan Approval API")

Instrumentator().instrument(app).expose(app)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message":"Loan API Running"}


@app.post("/loans/")
def create_loan(data: LoanSchema):
    db = SessionLocal()

    loan = Loan(**data.dict())

    db.add(loan)
    db.commit()
    db.refresh(loan)

    db.close()

    return loan


@app.get("/loans/{loan_id}")
def get_loan(loan_id: str):
    db = SessionLocal()

    loan = db.query(Loan).filter(
        Loan.id==loan_id
    ).first()

    db.close()

    if not loan:
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    return loan


@app.delete("/loans/{loan_id}")
def delete_loan(loan_id: str):

    db=SessionLocal()

    loan=db.query(Loan).filter(
        Loan.id==loan_id
    ).first()

    if not loan:
        db.close()
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    db.delete(loan)

    db.commit()

    db.close()

    return {"deleted":loan_id}