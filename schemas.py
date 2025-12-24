from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Restaurants(BaseModel):
    partner_user_id: Optional[int]=None
    name: Optional[str]=None
    cuisine_type: Optional[str]=None
    address_geo: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRestaurants(BaseModel):
    partner_user_id: Optional[int]=None
    name: Optional[str]=None
    cuisine_type: Optional[str]=None
    address_geo: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[float]=None
    is_available: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[float]=None
    is_available: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    menu_item_id: int
    quantity: Optional[int]=None
    modifiers_applied: Optional[str]=None


class ReadOrderItems(BaseModel):
    order_id: int
    menu_item_id: int
    quantity: Optional[int]=None
    modifiers_applied: Optional[str]=None
    class Config:
        from_attributes = True




class PostOrders(BaseModel):
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    restaurant_id: Optional[int]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: int = Field(...)
    menu_item_id: int = Field(...)
    quantity: Optional[int]=None
    modifiers_applied: Optional[str]=None

    class Config:
        from_attributes = True



class PutMenuItemsId(BaseModel):
    id: int = Field(...)
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    is_available: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMenuItems(BaseModel):
    restaurant_id: Optional[int]=None
    name: Optional[str]=None
    price: Optional[str]=None
    is_available: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRestaurants(BaseModel):
    partner_user_id: Optional[int]=None
    name: Optional[str]=None
    cuisine_type: Optional[str]=None
    address_geo: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRestaurantsId(BaseModel):
    id: int = Field(...)
    partner_user_id: Optional[int]=None
    name: Optional[str]=None
    cuisine_type: Optional[str]=None
    address_geo: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsOrderId(BaseModel):
    order_id: int = Field(...)
    menu_item_id: int = Field(...)
    quantity: Optional[int]=None
    modifiers_applied: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsOrderIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_order_id"""
    order_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for get_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsOrderIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_order_id"""
    order_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
