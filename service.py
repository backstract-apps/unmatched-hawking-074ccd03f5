from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if isinstance(date_string, datetime):
        return date_string
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_drugs(
    request: Request,
    db: Session,
):

    query = db.query(models.Drugs)

    drugs_all = query.all()
    drugs_all = (
        [new_data.to_dict() for new_data in drugs_all] if drugs_all else drugs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drugs_all": drugs_all},
    }
    return res


async def get_patients(
    request: Request,
    db: Session,
):

    query = db.query(models.Patients)

    patients_all = query.all()
    patients_all = (
        [new_data.to_dict() for new_data in patients_all]
        if patients_all
        else patients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_all": patients_all},
    }
    return res


async def get_purchase_order_items(
    request: Request,
    db: Session,
):

    query = db.query(models.PurchaseOrderItems)

    purchase_order_items_all = query.all()
    purchase_order_items_all = (
        [new_data.to_dict() for new_data in purchase_order_items_all]
        if purchase_order_items_all
        else purchase_order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_order_items_all": purchase_order_items_all},
    }
    return res


async def get_sale_items(
    request: Request,
    db: Session,
):

    query = db.query(models.SaleItems)

    sale_items_all = query.all()
    sale_items_all = (
        [new_data.to_dict() for new_data in sale_items_all]
        if sale_items_all
        else sale_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_items_all": sale_items_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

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


async def get_purchase_orders(
    request: Request,
    db: Session,
):

    query = db.query(models.PurchaseOrders)

    purchase_orders_all = query.all()
    purchase_orders_all = (
        [new_data.to_dict() for new_data in purchase_orders_all]
        if purchase_orders_all
        else purchase_orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_all": purchase_orders_all},
    }
    return res


async def get_prescription_items(
    request: Request,
    db: Session,
):

    query = db.query(models.PrescriptionItems)

    prescription_items_all = query.all()
    prescription_items_all = (
        [new_data.to_dict() for new_data in prescription_items_all]
        if prescription_items_all
        else prescription_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescription_items_all": prescription_items_all},
    }
    return res


async def get_prescriptions(
    request: Request,
    db: Session,
):

    query = db.query(models.Prescriptions)

    prescriptions_all = query.all()
    prescriptions_all = (
        [new_data.to_dict() for new_data in prescriptions_all]
        if prescriptions_all
        else prescriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescriptions_all": prescriptions_all},
    }
    return res


async def get_suppliers(
    request: Request,
    db: Session,
):

    query = db.query(models.Suppliers)

    suppliers_all = query.all()
    suppliers_all = (
        [new_data.to_dict() for new_data in suppliers_all]
        if suppliers_all
        else suppliers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_all": suppliers_all},
    }
    return res


async def get_sales(
    request: Request,
    db: Session,
):

    query = db.query(models.Sales)

    sales_all = query.all()
    sales_all = (
        [new_data.to_dict() for new_data in sales_all] if sales_all else sales_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_all": sales_all},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJyZWFsbWVtb2JpMDQzQGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogIjQ1ZDdiNjNjN2I5NTRiYWNiNjYwYjI5Y2QzNzQ2ZTk3IiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMDEiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIlNhbG1hblBvc2h0b24iLCAic2lnbnVwX3F1ZXN0aW9uIjogMywgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3ODIzNjUwNjMsICJleHBpcnlfdGltZSI6IDE3ODIzNjUwNjN9T9aTOPK4GZWhvfxTIEQMfW7MzV9ytXr2jomgkykokjZrYFKnnZQT2fgi6_e3SBkqUnSK3TMILLKu149P3Kv_Bg",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_149030008ca244e39d4230dc9271cf51",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """8lSaFpQ8Z1ZeBscdAuX1pNZiVLGlrC95lO_G4Tt3PoQ="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """8lSaFpQ8Z1ZeBscdAuX1pNZiVLGlrC95lO_G4Tt3PoQ="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """8lSaFpQ8Z1ZeBscdAuX1pNZiVLGlrC95lO_G4Tt3PoQ=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def get_drugs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Drugs)
    query = query.filter(and_(models.Drugs.id == id))

    drugs_one = query.first()

    drugs_one = (
        (drugs_one.to_dict() if hasattr(drugs_one, "to_dict") else vars(drugs_one))
        if drugs_one
        else drugs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drugs_one": drugs_one},
    }
    return res


async def post_drugs(
    request: Request,
    db: Session,
    raw_data: schemas.PostDrugs,
):
    name: str = raw_data.name
    generic_name: str = raw_data.generic_name
    category: str = raw_data.category
    barcode: str = raw_data.barcode
    unit: str = raw_data.unit
    purchase_price: float = raw_data.purchase_price
    selling_price: float = raw_data.selling_price
    stock_quantity: Union[int, float] = raw_data.stock_quantity
    reorder_threshold: Union[int, float] = raw_data.reorder_threshold
    batch_number: str = raw_data.batch_number
    expiry_date_dt: str = convert_to_datetime(raw_data.expiry_date_dt)
    supplier_id: Union[int, float] = raw_data.supplier_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "unit": unit,
        "barcode": barcode,
        "category": category,
        "supplier_id": supplier_id,
        "batch_number": batch_number,
        "generic_name": generic_name,
        "created_at_dt": created_at_dt,
        "selling_price": selling_price,
        "updated_at_dt": updated_at_dt,
        "expiry_date_dt": expiry_date_dt,
        "purchase_price": purchase_price,
        "stock_quantity": stock_quantity,
        "reorder_threshold": reorder_threshold,
    }
    new_drugs = models.Drugs(**record_to_be_added)
    db.add(new_drugs)
    db.commit()
    db.refresh(new_drugs)
    drugs_inserted_record = new_drugs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drugs_inserted_record": drugs_inserted_record},
    }
    return res


async def put_drugs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDrugsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    generic_name: str = raw_data.generic_name
    category: str = raw_data.category
    barcode: str = raw_data.barcode
    unit: str = raw_data.unit
    purchase_price: float = raw_data.purchase_price
    selling_price: float = raw_data.selling_price
    stock_quantity: Union[int, float] = raw_data.stock_quantity
    reorder_threshold: Union[int, float] = raw_data.reorder_threshold
    batch_number: str = raw_data.batch_number
    expiry_date_dt: str = convert_to_datetime(raw_data.expiry_date_dt)
    supplier_id: Union[int, float] = raw_data.supplier_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Drugs)
    query = query.filter(and_(models.Drugs.id == id))
    drugs_edited_record = query.first()

    if drugs_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "unit": unit,
            "barcode": barcode,
            "category": category,
            "supplier_id": supplier_id,
            "batch_number": batch_number,
            "generic_name": generic_name,
            "created_at_dt": created_at_dt,
            "selling_price": selling_price,
            "updated_at_dt": updated_at_dt,
            "expiry_date_dt": expiry_date_dt,
            "purchase_price": purchase_price,
            "stock_quantity": stock_quantity,
            "reorder_threshold": reorder_threshold,
        }.items():
            setattr(drugs_edited_record, key, value)

        db.commit()

        db.refresh(drugs_edited_record)

        drugs_edited_record = (
            drugs_edited_record.to_dict()
            if hasattr(drugs_edited_record, "to_dict")
            else vars(drugs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drugs_edited_record": drugs_edited_record},
    }
    return res


async def delete_drugs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Drugs)
    query = query.filter(and_(models.Drugs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        drugs_deleted = record_to_delete.to_dict()
    else:
        drugs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"drugs_deleted": drugs_deleted},
    }
    return res


async def get_patients_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))

    patients_one = query.first()

    patients_one = (
        (
            patients_one.to_dict()
            if hasattr(patients_one, "to_dict")
            else vars(patients_one)
        )
        if patients_one
        else patients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_one": patients_one},
    }
    return res


async def post_patients(
    request: Request,
    db: Session,
    raw_data: schemas.PostPatients,
):
    full_name: str = raw_data.full_name
    phone: str = raw_data.phone
    date_of_birth_dt: str = convert_to_datetime(raw_data.date_of_birth_dt)
    allergies: str = raw_data.allergies
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "phone": phone,
        "allergies": allergies,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
        "date_of_birth_dt": date_of_birth_dt,
    }
    new_patients = models.Patients(**record_to_be_added)
    db.add(new_patients)
    db.commit()
    db.refresh(new_patients)
    patients_inserted_record = new_patients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_inserted_record": patients_inserted_record},
    }
    return res


async def put_patients_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPatientsId,
):
    id: str = raw_data.id
    full_name: str = raw_data.full_name
    phone: str = raw_data.phone
    date_of_birth_dt: str = convert_to_datetime(raw_data.date_of_birth_dt)
    allergies: str = raw_data.allergies
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))
    patients_edited_record = query.first()

    if patients_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "phone": phone,
            "allergies": allergies,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
            "date_of_birth_dt": date_of_birth_dt,
        }.items():
            setattr(patients_edited_record, key, value)

        db.commit()

        db.refresh(patients_edited_record)

        patients_edited_record = (
            patients_edited_record.to_dict()
            if hasattr(patients_edited_record, "to_dict")
            else vars(patients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_edited_record": patients_edited_record},
    }
    return res


async def delete_patients_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Patients)
    query = query.filter(and_(models.Patients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        patients_deleted = record_to_delete.to_dict()
    else:
        patients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"patients_deleted": patients_deleted},
    }
    return res


async def get_sale_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SaleItems)
    query = query.filter(and_(models.SaleItems.id == id))

    sale_items_one = query.first()

    sale_items_one = (
        (
            sale_items_one.to_dict()
            if hasattr(sale_items_one, "to_dict")
            else vars(sale_items_one)
        )
        if sale_items_one
        else sale_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_items_one": sale_items_one},
    }
    return res


async def post_sale_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostSaleItems,
):
    sale_id: Union[int, float] = raw_data.sale_id
    drug_id: Union[int, float] = raw_data.drug_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "drug_id": drug_id,
        "sale_id": sale_id,
        "quantity": quantity,
        "unit_price": unit_price,
        "created_at_dt": created_at_dt,
    }
    new_sale_items = models.SaleItems(**record_to_be_added)
    db.add(new_sale_items)
    db.commit()
    db.refresh(new_sale_items)
    sale_items_inserted_record = new_sale_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_items_inserted_record": sale_items_inserted_record},
    }
    return res


async def put_sale_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSaleItemsId,
):
    id: str = raw_data.id
    sale_id: Union[int, float] = raw_data.sale_id
    drug_id: Union[int, float] = raw_data.drug_id
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SaleItems)
    query = query.filter(and_(models.SaleItems.id == id))
    sale_items_edited_record = query.first()

    if sale_items_edited_record:
        for key, value in {
            "id": id,
            "drug_id": drug_id,
            "sale_id": sale_id,
            "quantity": quantity,
            "unit_price": unit_price,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(sale_items_edited_record, key, value)

        db.commit()

        db.refresh(sale_items_edited_record)

        sale_items_edited_record = (
            sale_items_edited_record.to_dict()
            if hasattr(sale_items_edited_record, "to_dict")
            else vars(sale_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_items_edited_record": sale_items_edited_record},
    }
    return res


async def delete_sale_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SaleItems)
    query = query.filter(and_(models.SaleItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sale_items_deleted = record_to_delete.to_dict()
    else:
        sale_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_items_deleted": sale_items_deleted},
    }
    return res


async def get_purchase_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseOrderItems)
    query = query.filter(and_(models.PurchaseOrderItems.id == id))

    purchase_order_items_one = query.first()

    purchase_order_items_one = (
        (
            purchase_order_items_one.to_dict()
            if hasattr(purchase_order_items_one, "to_dict")
            else vars(purchase_order_items_one)
        )
        if purchase_order_items_one
        else purchase_order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_order_items_one": purchase_order_items_one},
    }
    return res


async def post_purchase_order_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostPurchaseOrderItems,
):
    purchase_order_id: Union[int, float] = raw_data.purchase_order_id
    drug_id: Union[int, float] = raw_data.drug_id
    quantity_ordered: Union[int, float] = raw_data.quantity_ordered
    unit_cost: float = raw_data.unit_cost
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "drug_id": drug_id,
        "unit_cost": unit_cost,
        "created_at_dt": created_at_dt,
        "quantity_ordered": quantity_ordered,
        "purchase_order_id": purchase_order_id,
    }
    new_purchase_order_items = models.PurchaseOrderItems(**record_to_be_added)
    db.add(new_purchase_order_items)
    db.commit()
    db.refresh(new_purchase_order_items)
    purchase_order_items_inserted_record = new_purchase_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "purchase_order_items_inserted_record": purchase_order_items_inserted_record
        },
    }
    return res


async def put_purchase_order_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPurchaseOrderItemsId,
):
    id: str = raw_data.id
    purchase_order_id: Union[int, float] = raw_data.purchase_order_id
    drug_id: Union[int, float] = raw_data.drug_id
    quantity_ordered: Union[int, float] = raw_data.quantity_ordered
    unit_cost: float = raw_data.unit_cost
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PurchaseOrderItems)
    query = query.filter(and_(models.PurchaseOrderItems.id == id))
    purchase_order_items_edited_record = query.first()

    if purchase_order_items_edited_record:
        for key, value in {
            "id": id,
            "drug_id": drug_id,
            "unit_cost": unit_cost,
            "created_at_dt": created_at_dt,
            "quantity_ordered": quantity_ordered,
            "purchase_order_id": purchase_order_id,
        }.items():
            setattr(purchase_order_items_edited_record, key, value)

        db.commit()

        db.refresh(purchase_order_items_edited_record)

        purchase_order_items_edited_record = (
            purchase_order_items_edited_record.to_dict()
            if hasattr(purchase_order_items_edited_record, "to_dict")
            else vars(purchase_order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "purchase_order_items_edited_record": purchase_order_items_edited_record
        },
    }
    return res


async def delete_purchase_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseOrderItems)
    query = query.filter(and_(models.PurchaseOrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        purchase_order_items_deleted = record_to_delete.to_dict()
    else:
        purchase_order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_order_items_deleted": purchase_order_items_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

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


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def get_purchase_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseOrders)
    query = query.filter(and_(models.PurchaseOrders.id == id))

    purchase_orders_one = query.first()

    purchase_orders_one = (
        (
            purchase_orders_one.to_dict()
            if hasattr(purchase_orders_one, "to_dict")
            else vars(purchase_orders_one)
        )
        if purchase_orders_one
        else purchase_orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_one": purchase_orders_one},
    }
    return res


async def post_purchase_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostPurchaseOrders,
):
    supplier_id: Union[int, float] = raw_data.supplier_id
    status: str = raw_data.status
    order_date_dt: str = convert_to_datetime(raw_data.order_date_dt)
    received_date_dt: str = convert_to_datetime(raw_data.received_date_dt)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "supplier_id": supplier_id,
        "created_at_dt": created_at_dt,
        "order_date_dt": order_date_dt,
        "updated_at_dt": updated_at_dt,
        "received_date_dt": received_date_dt,
    }
    new_purchase_orders = models.PurchaseOrders(**record_to_be_added)
    db.add(new_purchase_orders)
    db.commit()
    db.refresh(new_purchase_orders)
    purchase_orders_inserted_record = new_purchase_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_inserted_record": purchase_orders_inserted_record},
    }
    return res


async def put_purchase_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPurchaseOrdersId,
):
    id: str = raw_data.id
    supplier_id: Union[int, float] = raw_data.supplier_id
    status: str = raw_data.status
    order_date_dt: str = convert_to_datetime(raw_data.order_date_dt)
    received_date_dt: str = convert_to_datetime(raw_data.received_date_dt)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.PurchaseOrders)
    query = query.filter(and_(models.PurchaseOrders.id == id))
    purchase_orders_edited_record = query.first()

    if purchase_orders_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "supplier_id": supplier_id,
            "created_at_dt": created_at_dt,
            "order_date_dt": order_date_dt,
            "updated_at_dt": updated_at_dt,
            "received_date_dt": received_date_dt,
        }.items():
            setattr(purchase_orders_edited_record, key, value)

        db.commit()

        db.refresh(purchase_orders_edited_record)

        purchase_orders_edited_record = (
            purchase_orders_edited_record.to_dict()
            if hasattr(purchase_orders_edited_record, "to_dict")
            else vars(purchase_orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_edited_record": purchase_orders_edited_record},
    }
    return res


async def delete_purchase_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PurchaseOrders)
    query = query.filter(and_(models.PurchaseOrders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        purchase_orders_deleted = record_to_delete.to_dict()
    else:
        purchase_orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"purchase_orders_deleted": purchase_orders_deleted},
    }
    return res


async def get_prescription_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PrescriptionItems)
    query = query.filter(and_(models.PrescriptionItems.id == id))

    prescription_items_one = query.first()

    prescription_items_one = (
        (
            prescription_items_one.to_dict()
            if hasattr(prescription_items_one, "to_dict")
            else vars(prescription_items_one)
        )
        if prescription_items_one
        else prescription_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescription_items_one": prescription_items_one},
    }
    return res


async def post_prescription_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostPrescriptionItems,
):
    prescription_id: Union[int, float] = raw_data.prescription_id
    drug_id: Union[int, float] = raw_data.drug_id
    quantity: Union[int, float] = raw_data.quantity
    dosage_instructions: str = raw_data.dosage_instructions
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "drug_id": drug_id,
        "quantity": quantity,
        "created_at_dt": created_at_dt,
        "prescription_id": prescription_id,
        "dosage_instructions": dosage_instructions,
    }
    new_prescription_items = models.PrescriptionItems(**record_to_be_added)
    db.add(new_prescription_items)
    db.commit()
    db.refresh(new_prescription_items)
    prescription_items_inserted_record = new_prescription_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "prescription_items_inserted_record": prescription_items_inserted_record
        },
    }
    return res


async def put_prescription_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPrescriptionItemsId,
):
    id: str = raw_data.id
    prescription_id: Union[int, float] = raw_data.prescription_id
    drug_id: Union[int, float] = raw_data.drug_id
    quantity: Union[int, float] = raw_data.quantity
    dosage_instructions: str = raw_data.dosage_instructions
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PrescriptionItems)
    query = query.filter(and_(models.PrescriptionItems.id == id))
    prescription_items_edited_record = query.first()

    if prescription_items_edited_record:
        for key, value in {
            "id": id,
            "drug_id": drug_id,
            "quantity": quantity,
            "created_at_dt": created_at_dt,
            "prescription_id": prescription_id,
            "dosage_instructions": dosage_instructions,
        }.items():
            setattr(prescription_items_edited_record, key, value)

        db.commit()

        db.refresh(prescription_items_edited_record)

        prescription_items_edited_record = (
            prescription_items_edited_record.to_dict()
            if hasattr(prescription_items_edited_record, "to_dict")
            else vars(prescription_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescription_items_edited_record": prescription_items_edited_record},
    }
    return res


async def delete_prescription_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PrescriptionItems)
    query = query.filter(and_(models.PrescriptionItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        prescription_items_deleted = record_to_delete.to_dict()
    else:
        prescription_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescription_items_deleted": prescription_items_deleted},
    }
    return res


async def get_prescriptions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Prescriptions)
    query = query.filter(and_(models.Prescriptions.id == id))

    prescriptions_one = query.first()

    prescriptions_one = (
        (
            prescriptions_one.to_dict()
            if hasattr(prescriptions_one, "to_dict")
            else vars(prescriptions_one)
        )
        if prescriptions_one
        else prescriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescriptions_one": prescriptions_one},
    }
    return res


async def post_prescriptions(
    request: Request,
    db: Session,
    raw_data: schemas.PostPrescriptions,
):
    patient_id: Union[int, float] = raw_data.patient_id
    prescribed_by: str = raw_data.prescribed_by
    date_issued_dt: str = convert_to_datetime(raw_data.date_issued_dt)
    status: str = raw_data.status
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "patient_id": patient_id,
        "created_at_dt": created_at_dt,
        "prescribed_by": prescribed_by,
        "updated_at_dt": updated_at_dt,
        "date_issued_dt": date_issued_dt,
    }
    new_prescriptions = models.Prescriptions(**record_to_be_added)
    db.add(new_prescriptions)
    db.commit()
    db.refresh(new_prescriptions)
    prescriptions_inserted_record = new_prescriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescriptions_inserted_record": prescriptions_inserted_record},
    }
    return res


async def put_prescriptions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPrescriptionsId,
):
    id: str = raw_data.id
    patient_id: Union[int, float] = raw_data.patient_id
    prescribed_by: str = raw_data.prescribed_by
    date_issued_dt: str = convert_to_datetime(raw_data.date_issued_dt)
    status: str = raw_data.status
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Prescriptions)
    query = query.filter(and_(models.Prescriptions.id == id))
    prescriptions_edited_record = query.first()

    if prescriptions_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "patient_id": patient_id,
            "created_at_dt": created_at_dt,
            "prescribed_by": prescribed_by,
            "updated_at_dt": updated_at_dt,
            "date_issued_dt": date_issued_dt,
        }.items():
            setattr(prescriptions_edited_record, key, value)

        db.commit()

        db.refresh(prescriptions_edited_record)

        prescriptions_edited_record = (
            prescriptions_edited_record.to_dict()
            if hasattr(prescriptions_edited_record, "to_dict")
            else vars(prescriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescriptions_edited_record": prescriptions_edited_record},
    }
    return res


async def delete_prescriptions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Prescriptions)
    query = query.filter(and_(models.Prescriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        prescriptions_deleted = record_to_delete.to_dict()
    else:
        prescriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"prescriptions_deleted": prescriptions_deleted},
    }
    return res


async def get_suppliers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))

    suppliers_one = query.first()

    suppliers_one = (
        (
            suppliers_one.to_dict()
            if hasattr(suppliers_one, "to_dict")
            else vars(suppliers_one)
        )
        if suppliers_one
        else suppliers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_one": suppliers_one},
    }
    return res


async def post_suppliers(
    request: Request,
    db: Session,
    raw_data: schemas.PostSuppliers,
):
    company_name: str = raw_data.company_name
    contact_person: str = raw_data.contact_person
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "address": address,
        "company_name": company_name,
        "created_at_dt": created_at_dt,
        "contact_person": contact_person,
    }
    new_suppliers = models.Suppliers(**record_to_be_added)
    db.add(new_suppliers)
    db.commit()
    db.refresh(new_suppliers)
    suppliers_inserted_record = new_suppliers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_inserted_record": suppliers_inserted_record},
    }
    return res


async def put_suppliers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSuppliersId,
):
    id: str = raw_data.id
    company_name: str = raw_data.company_name
    contact_person: str = raw_data.contact_person
    phone: str = raw_data.phone
    email: str = raw_data.email
    address: str = raw_data.address
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))
    suppliers_edited_record = query.first()

    if suppliers_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "address": address,
            "company_name": company_name,
            "created_at_dt": created_at_dt,
            "contact_person": contact_person,
        }.items():
            setattr(suppliers_edited_record, key, value)

        db.commit()

        db.refresh(suppliers_edited_record)

        suppliers_edited_record = (
            suppliers_edited_record.to_dict()
            if hasattr(suppliers_edited_record, "to_dict")
            else vars(suppliers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_edited_record": suppliers_edited_record},
    }
    return res


async def delete_suppliers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        suppliers_deleted = record_to_delete.to_dict()
    else:
        suppliers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_deleted": suppliers_deleted},
    }
    return res


async def get_sales_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Sales)
    query = query.filter(and_(models.Sales.id == id))

    sales_one = query.first()

    sales_one = (
        (sales_one.to_dict() if hasattr(sales_one, "to_dict") else vars(sales_one))
        if sales_one
        else sales_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_one": sales_one},
    }
    return res


async def post_sales(
    request: Request,
    db: Session,
    raw_data: schemas.PostSales,
):
    patient_id: Union[int, float] = raw_data.patient_id
    prescription_id: Union[int, float] = raw_data.prescription_id
    subtotal: float = raw_data.subtotal
    discount: float = raw_data.discount
    total_amount: float = raw_data.total_amount
    payment_method: str = raw_data.payment_method
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "discount": discount,
        "subtotal": subtotal,
        "patient_id": patient_id,
        "total_amount": total_amount,
        "created_at_dt": created_at_dt,
        "payment_method": payment_method,
        "prescription_id": prescription_id,
    }
    new_sales = models.Sales(**record_to_be_added)
    db.add(new_sales)
    db.commit()
    db.refresh(new_sales)
    sales_inserted_record = new_sales.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_inserted_record": sales_inserted_record},
    }
    return res


async def put_sales_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSalesId,
):
    id: str = raw_data.id
    patient_id: Union[int, float] = raw_data.patient_id
    prescription_id: Union[int, float] = raw_data.prescription_id
    subtotal: float = raw_data.subtotal
    discount: float = raw_data.discount
    total_amount: float = raw_data.total_amount
    payment_method: str = raw_data.payment_method
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Sales)
    query = query.filter(and_(models.Sales.id == id))
    sales_edited_record = query.first()

    if sales_edited_record:
        for key, value in {
            "id": id,
            "discount": discount,
            "subtotal": subtotal,
            "patient_id": patient_id,
            "total_amount": total_amount,
            "created_at_dt": created_at_dt,
            "payment_method": payment_method,
            "prescription_id": prescription_id,
        }.items():
            setattr(sales_edited_record, key, value)

        db.commit()

        db.refresh(sales_edited_record)

        sales_edited_record = (
            sales_edited_record.to_dict()
            if hasattr(sales_edited_record, "to_dict")
            else vars(sales_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_edited_record": sales_edited_record},
    }
    return res


async def delete_sales_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Sales)
    query = query.filter(and_(models.Sales.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sales_deleted = record_to_delete.to_dict()
    else:
        sales_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_deleted": sales_deleted},
    }
    return res
