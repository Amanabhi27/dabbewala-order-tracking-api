from enum import Enum
from datetime import datetime
from sqlmodel import SQLModel, Field  # pyright: ignore[reportMissingImports]
from typing import Optional

# orderstatus(enum)->preparing,picked_up,in_transit,delivered
class OrderStatus(str, Enum):
    preparing = "preparing"
    picked_up = "picked_up"
    in_transit = "in_transit"
    delivered = "delivered"

#database tabel for orders
#id(primary key)
#customer_name(str)
#delivery_address(str)
#items(str)
#status(orderstatus)
#created_at
#updated_at
class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    delivery_address: str
    items: str
    status: OrderStatus = Field(default=OrderStatus.preparing)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

# schema for creating  new order
class OrderCreate(SQLModel):
    customer_name: str
    delivery_address: str
    items: str

#schema for updating an order's status
#order update
#status(orderstatus
#delivery_address(optional)
class OrderUpdate(SQLModel):
    status: Optional[OrderStatus] = None
    delivery_address: Optional[str] = None

class StatusLog(SQLModel):
    order_id: int
    old_status: str
    new_status: str
    changed_at: datetime 
    