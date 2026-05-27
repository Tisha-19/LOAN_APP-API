from pydantic import BaseModel
class LoanSchema(BaseModel):
    id:str|None=None
    gender:str
    married:str
    dependents:str
    education:str
    self_employed:str
    applicant_income:float
    coapplicant_income:float
    loan_amount:float
    loan_amount_term:float
    credit_history:float
    property_area:str
    loan_status:str|None=None
