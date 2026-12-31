from fastapi import APIRouter,Depends,Request
from sqlalchemy.orm import Session
from schemas import AIQuery
from services.ai_service import ai_creation
from services.auth_service import user_dependency
from db.session import get_db
router = APIRouter()

@router.post('/AI')
async def ai_route(user:user_dependency,ai:AIQuery,request:Request,db:Session = Depends(get_db)):
    client = request.app.state.client
    ai_logic = await ai_creation(ai,client,db, user["user_id"])
    return ai_logic
