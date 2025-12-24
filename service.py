from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    user_id: int = raw_data.user_id
    restaurant_id: int = raw_data.restaurant_id
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "restaurant_id": restaurant_id,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    # db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def get_restaurants(db: Session):

    query = db.query(models.Restaurants)

    restaurants_all = query.all()
    restaurants_all = (
        [new_data.to_dict() for new_data in restaurants_all]
        if restaurants_all
        else restaurants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_all": restaurants_all},
    }
    return res


async def get_order_items(db: Session):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    restaurant_id: int = raw_data.restaurant_id
    status: str = raw_data.status
    total_amount: float = raw_data.total_amount
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()

        # db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_order_items(db: Session, raw_data: schemas.PostOrderItems):
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    modifiers_applied: str = raw_data.modifiers_applied

    record_to_be_added = {
        "order_id": order_id,
        "quantity": quantity,
        "menu_item_id": menu_item_id,
        "modifiers_applied": modifiers_applied,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    # db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def delete_order_items_order_id(db: Session, order_id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.order_id == order_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def put_menu_items_id(db: Session, raw_data: schemas.PutMenuItemsId):
    id: int = raw_data.id
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    price: float = raw_data.price
    is_available: int = raw_data.is_available
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))
    menu_items_edited_record = query.first()

    if menu_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "is_available": is_available,
            "created_at_dt": created_at_dt,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(menu_items_edited_record, key, value)

        db.commit()

        # db.refresh(menu_items_edited_record)

        menu_items_edited_record = (
            menu_items_edited_record.to_dict()
            if hasattr(menu_items_edited_record, "to_dict")
            else vars(menu_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_edited_record": menu_items_edited_record},
    }
    return res


async def delete_menu_items_id(db: Session, id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        menu_items_deleted = record_to_delete.to_dict()
    else:
        menu_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_deleted": menu_items_deleted},
    }
    return res


async def post_menu_items(db: Session, raw_data: schemas.PostMenuItems):
    restaurant_id: int = raw_data.restaurant_id
    name: str = raw_data.name
    price: str = raw_data.price
    is_available: int = raw_data.is_available
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "price": price,
        "is_available": is_available,
        "created_at_dt": created_at_dt,
        "restaurant_id": restaurant_id,
    }
    new_menu_items = models.MenuItems(**record_to_be_added)
    db.add(new_menu_items)
    db.commit()
    # db.refresh(new_menu_items)
    menu_items_inserted_record = new_menu_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_inserted_record": menu_items_inserted_record},
    }
    return res


async def get_restaurants_id(db: Session, id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    restaurants_one = query.first()

    restaurants_one = (
        (
            restaurants_one.to_dict()
            if hasattr(restaurants_one, "to_dict")
            else vars(restaurants_one)
        )
        if restaurants_one
        else restaurants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_one": restaurants_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "phone_number": phone_number,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_menu_items_id(db: Session, id: int):

    query = db.query(models.MenuItems)
    query = query.filter(and_(models.MenuItems.id == id))

    menu_items_one = query.first()

    menu_items_one = (
        (
            menu_items_one.to_dict()
            if hasattr(menu_items_one, "to_dict")
            else vars(menu_items_one)
        )
        if menu_items_one
        else menu_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_one": menu_items_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_menu_items(db: Session):

    query = db.query(models.MenuItems)

    menu_items_all = query.all()
    menu_items_all = (
        [new_data.to_dict() for new_data in menu_items_all]
        if menu_items_all
        else menu_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"menu_items_all": menu_items_all},
    }
    return res


async def post_restaurants(db: Session, raw_data: schemas.PostRestaurants):
    partner_user_id: int = raw_data.partner_user_id
    name: str = raw_data.name
    cuisine_type: str = raw_data.cuisine_type
    address_geo: str = raw_data.address_geo
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "address_geo": address_geo,
        "cuisine_type": cuisine_type,
        "created_at_dt": created_at_dt,
        "partner_user_id": partner_user_id,
    }
    new_restaurants = models.Restaurants(**record_to_be_added)
    db.add(new_restaurants)
    db.commit()
    # db.refresh(new_restaurants)
    restaurants_inserted_record = new_restaurants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_inserted_record": restaurants_inserted_record},
    }
    return res


async def put_restaurants_id(db: Session, raw_data: schemas.PutRestaurantsId):
    id: int = raw_data.id
    partner_user_id: int = raw_data.partner_user_id
    name: str = raw_data.name
    cuisine_type: str = raw_data.cuisine_type
    address_geo: str = raw_data.address_geo
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))
    restaurants_edited_record = query.first()

    if restaurants_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address_geo": address_geo,
            "cuisine_type": cuisine_type,
            "created_at_dt": created_at_dt,
            "partner_user_id": partner_user_id,
        }.items():
            setattr(restaurants_edited_record, key, value)

        db.commit()

        # db.refresh(restaurants_edited_record)

        restaurants_edited_record = (
            restaurants_edited_record.to_dict()
            if hasattr(restaurants_edited_record, "to_dict")
            else vars(restaurants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_edited_record": restaurants_edited_record},
    }
    return res


async def delete_restaurants_id(db: Session, id: int):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        restaurants_deleted = record_to_delete.to_dict()
    else:
        restaurants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_deleted": restaurants_deleted},
    }
    return res


async def get_order_items_order_id(db: Session, order_id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.order_id == order_id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    phone_number: str = raw_data.phone_number
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "phone_number": phone_number,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_order_items_order_id(db: Session, raw_data: schemas.PutOrderItemsOrderId):
    order_id: int = raw_data.order_id
    menu_item_id: int = raw_data.menu_item_id
    quantity: int = raw_data.quantity
    modifiers_applied: str = raw_data.modifiers_applied

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.order_id == order_id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "order_id": order_id,
            "quantity": quantity,
            "menu_item_id": menu_item_id,
            "modifiers_applied": modifiers_applied,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()

        # db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res
