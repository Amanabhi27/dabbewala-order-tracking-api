import datetime
from select import select

from fastapi import APIRouter, Depends, HTTPException,Query
from database import get_session
from models import Order, OrderCreate, OrderUpdate, StatusLog, OrderStatus

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=Order)
def create_order(order: OrderCreate, session=Depends(get_session)):
    db_order = Order(**order.model_dump())
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    return db_order

@router.get("/", response_model=list[Order])
def list_orders(
    status: OrderStatus | None = Query(default=None, description="Filter orders by status"),
    created_date:str | None = Query(default=None, description="Filter orders by created date (YYYY-MM-DD)"),
    skip: int =Query(0,ge=0),
    limit: int = Query(10, ge=1, le=100),
    session=Depends(get_session)
):
   query=select(Order)

   if status:
       query=query.where(Order.status==status)
   if created_date:
       start=datetime.combine(created_date,datetime.min.time())
       end=datetime.combine(created_date,datetime.max.time())
       start=datetime.combine(datetime.strptime(created_date,"%Y-%m-%d"),datetime.min.time())
       end=datetime.combine(datetime.strptime(created_date,"%Y-%m-%d"),datetime.max.time())
       query=query.where(Order.created_at.between(start,end))
   query=query.offset(skip).limit(limit)
   return session.exec(query).all()