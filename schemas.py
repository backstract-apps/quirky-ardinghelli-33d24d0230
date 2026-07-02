from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Notifications(BaseModel):
    user_id: int
    notification_type: str
    message_body: str
    is_read: Optional[Union[int, float]]=None
    sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: int
    notification_type: str
    message_body: str
    is_read: Optional[Union[int, float]]=None
    sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    owner_user_id: int
    lot_name: str
    street_address: str
    city_name: str
    total_spaces_count: int
    hourly_rate_amount: float
    daily_rate_amount: Optional[float]=None
    operating_hours_text: Optional[str]=None
    lot_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadParkingLots(BaseModel):
    owner_user_id: int
    lot_name: str
    street_address: str
    city_name: str
    total_spaces_count: int
    hourly_rate_amount: float
    daily_rate_amount: Optional[float]=None
    operating_hours_text: Optional[str]=None
    lot_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpaces(BaseModel):
    lot_id: int
    space_number: str
    space_type: str
    space_status: str
    floor_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadParkingSpaces(BaseModel):
    lot_id: int
    space_number: str
    space_type: str
    space_status: str
    floor_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    reservation_id: int
    payment_amount: float
    payment_method: str
    payment_status: str
    transaction_id: Optional[str]=None
    processed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    reservation_id: int
    payment_amount: float
    payment_method: str
    payment_status: str
    transaction_id: Optional[str]=None
    processed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    driver_user_id: int
    space_id: int
    start_time_dt: Any
    end_time_dt: Any
    total_amount: float
    payment_status: str
    reservation_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadReservations(BaseModel):
    driver_user_id: int
    space_id: int
    start_time_dt: Any
    end_time_dt: Any
    total_amount: float
    payment_status: str
    reservation_status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    user_role: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    user_role: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    user_role: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    user_role: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Union[int, float] = Field(...)
    notification_type: str = Field(..., max_length=50)
    message_body: str = Field(..., max_length=100)
    is_read: Optional[Union[int, float]]=None
    sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    reservation_id: Union[int, float] = Field(...)
    payment_amount: Any = Field(...)
    payment_method: str = Field(..., max_length=50)
    payment_status: str = Field(..., max_length=20)
    transaction_id: Optional[str]=None
    processed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    reservation_id: Union[int, float] = Field(...)
    payment_amount: Any = Field(...)
    payment_method: str = Field(..., max_length=50)
    payment_status: str = Field(..., max_length=20)
    transaction_id: Optional[str]=None
    processed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    notification_type: str = Field(..., max_length=50)
    message_body: str = Field(..., max_length=100)
    is_read: Optional[Union[int, float]]=None
    sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostParkingSpaces(BaseModel):
    lot_id: Union[int, float] = Field(...)
    space_number: str = Field(..., max_length=20)
    space_type: str = Field(..., max_length=50)
    space_status: str = Field(..., max_length=20)
    floor_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpacesId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Union[int, float] = Field(...)
    space_number: str = Field(..., max_length=20)
    space_type: str = Field(..., max_length=50)
    space_status: str = Field(..., max_length=20)
    floor_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    owner_user_id: Union[int, float] = Field(...)
    lot_name: str = Field(..., max_length=100)
    street_address: str = Field(..., max_length=255)
    city_name: str = Field(..., max_length=100)
    total_spaces_count: Union[int, float] = Field(...)
    hourly_rate_amount: Any = Field(...)
    daily_rate_amount: Optional[Any]=None
    operating_hours_text: Optional[str]=None
    lot_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    driver_user_id: Union[int, float] = Field(...)
    space_id: Union[int, float] = Field(...)
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    payment_status: str = Field(..., max_length=20)
    reservation_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: str = Field(..., max_length=100)
    driver_user_id: Union[int, float] = Field(...)
    space_id: Union[int, float] = Field(...)
    start_time_dt: str = Field(..., max_length=100)
    end_time_dt: str = Field(..., max_length=100)
    total_amount: Any = Field(...)
    payment_status: str = Field(..., max_length=20)
    reservation_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: str = Field(..., max_length=100)
    owner_user_id: Union[int, float] = Field(...)
    lot_name: str = Field(..., max_length=100)
    street_address: str = Field(..., max_length=255)
    city_name: str = Field(..., max_length=100)
    total_spaces_count: Union[int, float] = Field(...)
    hourly_rate_amount: Any = Field(...)
    daily_rate_amount: Optional[Any]=None
    operating_hours_text: Optional[str]=None
    lot_status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpacesIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpacesIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spaces_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
