import os
from dotenv import load_dotenv
from pyairtable import Table
from pyairtable.formulas import match
from fastapi import HTTPException

load_dotenv()

API_KEY = os.getenv("AIRTABLE_API_KEY")
BASE_ID = os.getenv("BASE_ID")
TABLE_NAME = os.getenv("TABLE_NAME")

table = Table(API_KEY, BASE_ID, TABLE_NAME)


# CREATE
def create_user(data: dict):
    return table.create(data)


# READ ALL
def get_users():
    return table.all()


# READ ONE
def get_record_by_email_and_name(email_id: str, name: str):
    formula = match({"email_id": email_id, "name": name})
    record = table.first(formula=formula)
    return record


# UPDATE (by record ID)
def update_user(record_id: str, data: dict):
    return table.update(record_id, data)


# DELETE
def delete_user(record_id: str):
    table.delete(record_id)
