from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.session import get_db
from schemas import AccountCreate
from services.account_service import account_registration
from services.auth_service import user_dependency
router = APIRouter()

@router.post('/Accounts')
async def create_account_route(user:user_dependency,account: AccountCreate, db: Session = Depends(get_db)):
    new_account = account_registration(account, db,user["user_id"])
    return {"account_id": new_account.id}