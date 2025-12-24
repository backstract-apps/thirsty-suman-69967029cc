from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Restaurants(Base):
    __tablename__ = 'restaurants'
    id = Column(Integer, primary_key=True, autoincrement=True )
    partner_user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    cuisine_type = Column(String, primary_key=False )
    address_geo = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class MenuItems(Base):
    __tablename__ = 'menu_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    restaurant_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    is_available = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Orders(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    restaurant_id = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    total_amount = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class OrderItems(Base):
    __tablename__ = 'order_items'
    order_id = Column(Integer, primary_key=True )
    menu_item_id = Column(Integer, primary_key=True )
    quantity = Column(Integer, primary_key=False )
    modifiers_applied = Column(String, primary_key=False )


