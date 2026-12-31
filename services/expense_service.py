from sqlalchemy.orm import Session
from schemas import ExpenseFilter
from calculations import expense_calculator
from repositories.expense_repository import create_expenses
from repositories.account_repository import account_lookup
from fastapi import HTTPException

def log_expenses(raw_data: ExpenseFilter, db: Session,user_id:int):
    receipts_list = []
    for items in raw_data.receipts:
        account = account_lookup(items.account_id,db)
        if account is None or account.user_id != user_id:
            raise HTTPException(status_code=403, detail="You do not have access to this account")
        receipts_dict = items.model_dump()
        receipts_list.append(receipts_dict)

    create_expenses(receipts_list, db)
    final_calculation = expense_calculator(raw_data=receipts_list)
    return final_calculation