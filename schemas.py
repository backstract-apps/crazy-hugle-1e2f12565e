from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Groups(BaseModel):
    admin_user_id: Optional[int]=None
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGroups(BaseModel):
    admin_user_id: Optional[int]=None
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    group_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    group_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    category: Optional[str]=None
    expense_date: Optional[datetime.date]=None


class ReadExpenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    category: Optional[str]=None
    expense_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Reminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[datetime.date]=None
    amount: Optional[float]=None
    status: Optional[str]=None


class ReadReminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[datetime.date]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadNotes(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostReminders(BaseModel):
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    amount: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroups(BaseModel):
    admin_user_id: Optional[int]=None
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    category: Optional[str]=None
    expense_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    group_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupsId(BaseModel):
    id: int = Field(...)
    admin_user_id: Optional[int]=None
    name: Optional[str]=None
    invite_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    category: Optional[str]=None
    expense_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRemindersId(BaseModel):
    id: int = Field(...)
    group_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    amount: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroupsIdQueryParams(BaseModel):
    """Query parameter validation for get_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupsIdQueryParams(BaseModel):
    """Query parameter validation for delete_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
