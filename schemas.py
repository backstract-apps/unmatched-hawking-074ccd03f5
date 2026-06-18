from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Drugs(BaseModel):
    name: str
    generic_name: Optional[str]=None
    category: Optional[str]=None
    barcode: Optional[str]=None
    unit: Optional[str]=None
    purchase_price: Optional[float]=None
    selling_price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    reorder_threshold: Optional[Union[int, float]]=None
    batch_number: Optional[str]=None
    expiry_date_dt: Optional[Any]=None
    supplier_id: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadDrugs(BaseModel):
    name: str
    generic_name: Optional[str]=None
    category: Optional[str]=None
    barcode: Optional[str]=None
    unit: Optional[str]=None
    purchase_price: Optional[float]=None
    selling_price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    reorder_threshold: Optional[Union[int, float]]=None
    batch_number: Optional[str]=None
    expiry_date_dt: Optional[Any]=None
    supplier_id: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Patients(BaseModel):
    full_name: str
    phone: Optional[str]=None
    date_of_birth_dt: Optional[Any]=None
    allergies: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPatients(BaseModel):
    full_name: str
    phone: Optional[str]=None
    date_of_birth_dt: Optional[Any]=None
    allergies: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PrescriptionItems(BaseModel):
    prescription_id: int
    drug_id: int
    quantity: Optional[Union[int, float]]=None
    dosage_instructions: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPrescriptionItems(BaseModel):
    prescription_id: int
    drug_id: int
    quantity: Optional[Union[int, float]]=None
    dosage_instructions: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Prescriptions(BaseModel):
    patient_id: int
    prescribed_by: Optional[str]=None
    date_issued_dt: Optional[Any]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPrescriptions(BaseModel):
    patient_id: int
    prescribed_by: Optional[str]=None
    date_issued_dt: Optional[Any]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PurchaseOrderItems(BaseModel):
    purchase_order_id: int
    drug_id: int
    quantity_ordered: Optional[Union[int, float]]=None
    unit_cost: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadPurchaseOrderItems(BaseModel):
    purchase_order_id: int
    drug_id: int
    quantity_ordered: Optional[Union[int, float]]=None
    unit_cost: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PurchaseOrders(BaseModel):
    supplier_id: int
    status: Optional[str]=None
    order_date_dt: Optional[Any]=None
    received_date_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPurchaseOrders(BaseModel):
    supplier_id: int
    status: Optional[str]=None
    order_date_dt: Optional[Any]=None
    received_date_dt: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SaleItems(BaseModel):
    sale_id: int
    drug_id: int
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadSaleItems(BaseModel):
    sale_id: int
    drug_id: int
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Sales(BaseModel):
    patient_id: Optional[Union[int, float]]=None
    prescription_id: Optional[Union[int, float]]=None
    subtotal: Optional[float]=None
    discount: Optional[float]=None
    total_amount: Optional[float]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSales(BaseModel):
    patient_id: Optional[Union[int, float]]=None
    prescription_id: Optional[Union[int, float]]=None
    subtotal: Optional[float]=None
    discount: Optional[float]=None
    total_amount: Optional[float]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Suppliers(BaseModel):
    company_name: str
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSuppliers(BaseModel):
    company_name: str
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None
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




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostDrugs(BaseModel):
    name: str = Field(..., max_length=255)
    generic_name: Optional[str]=None
    category: Optional[str]=None
    barcode: Optional[str]=None
    unit: Optional[str]=None
    purchase_price: Optional[Any]=None
    selling_price: Optional[Any]=None
    stock_quantity: Optional[int]=None
    reorder_threshold: Optional[int]=None
    batch_number: Optional[str]=None
    expiry_date_dt: Optional[str]=None
    supplier_id: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDrugsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    generic_name: Optional[str]=None
    category: Optional[str]=None
    barcode: Optional[str]=None
    unit: Optional[str]=None
    purchase_price: Optional[Any]=None
    selling_price: Optional[Any]=None
    stock_quantity: Optional[int]=None
    reorder_threshold: Optional[int]=None
    batch_number: Optional[str]=None
    expiry_date_dt: Optional[str]=None
    supplier_id: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPatients(BaseModel):
    full_name: str = Field(..., max_length=255)
    phone: Optional[str]=None
    date_of_birth_dt: Optional[str]=None
    allergies: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPatientsId(BaseModel):
    id: str = Field(..., max_length=100)
    full_name: str = Field(..., max_length=255)
    phone: Optional[str]=None
    date_of_birth_dt: Optional[str]=None
    allergies: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSaleItems(BaseModel):
    sale_id: int = Field(...)
    drug_id: int = Field(...)
    quantity: Optional[int]=None
    unit_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSaleItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    sale_id: Union[int, float] = Field(...)
    drug_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPurchaseOrderItems(BaseModel):
    purchase_order_id: Union[int, float] = Field(...)
    drug_id: Union[int, float] = Field(...)
    quantity_ordered: Optional[Union[int, float]]=None
    unit_cost: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPurchaseOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    purchase_order_id: Union[int, float] = Field(...)
    drug_id: Union[int, float] = Field(...)
    quantity_ordered: Optional[Union[int, float]]=None
    unit_cost: Optional[Any]=None
    created_at_dt: Optional[str]=None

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



class PostPurchaseOrders(BaseModel):
    supplier_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    order_date_dt: Optional[str]=None
    received_date_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPurchaseOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    supplier_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    order_date_dt: Optional[str]=None
    received_date_dt: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPrescriptionItems(BaseModel):
    prescription_id: Union[int, float] = Field(...)
    drug_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    dosage_instructions: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPrescriptionItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    prescription_id: Union[int, float] = Field(...)
    drug_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    dosage_instructions: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPrescriptions(BaseModel):
    patient_id: Union[int, float] = Field(...)
    prescribed_by: Optional[str]=None
    date_issued_dt: Optional[str]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPrescriptionsId(BaseModel):
    id: str = Field(..., max_length=100)
    patient_id: Union[int, float] = Field(...)
    prescribed_by: Optional[str]=None
    date_issued_dt: Optional[str]=None
    status: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSuppliers(BaseModel):
    company_name: str = Field(..., max_length=255)
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSuppliersId(BaseModel):
    id: str = Field(..., max_length=100)
    company_name: str = Field(..., max_length=255)
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSales(BaseModel):
    patient_id: Optional[Union[int, float]]=None
    prescription_id: Optional[Union[int, float]]=None
    subtotal: Optional[Any]=None
    discount: Optional[Any]=None
    total_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSalesId(BaseModel):
    id: str = Field(..., max_length=100)
    patient_id: Optional[Union[int, float]]=None
    prescription_id: Optional[Union[int, float]]=None
    subtotal: Optional[Any]=None
    discount: Optional[Any]=None
    total_amount: Optional[Any]=None
    payment_method: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDrugsIdQueryParams(BaseModel):
    """Query parameter validation for get_drugs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDrugsIdQueryParams(BaseModel):
    """Query parameter validation for delete_drugs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPatientsIdQueryParams(BaseModel):
    """Query parameter validation for get_patients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePatientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_patients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSaleItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_sale_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSaleItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sale_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPurchaseOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_purchase_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePurchaseOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_purchase_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPurchaseOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_purchase_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePurchaseOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_purchase_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPrescriptionItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_prescription_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePrescriptionItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_prescription_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPrescriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_prescriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePrescriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_prescriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSuppliersIdQueryParams(BaseModel):
    """Query parameter validation for get_suppliers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSuppliersIdQueryParams(BaseModel):
    """Query parameter validation for delete_suppliers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSalesIdQueryParams(BaseModel):
    """Query parameter validation for get_sales_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSalesIdQueryParams(BaseModel):
    """Query parameter validation for delete_sales_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
