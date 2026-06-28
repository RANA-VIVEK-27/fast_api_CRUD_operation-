
from fastapi import FastAPI, HTTPException
from pydantic import EmailStr
from schemas import User, UserUpdate
import airtable

app = FastAPI(title="FastAPI CRUD with Airtable")


# CREATE
@app.post("/users")
def create_user(user: User):
    return airtable.create_user(user.dict())


# READ ALL
@app.get("/users")
def read_users():
    return airtable.get_users()


# READ ONE
@app.get("/users/{email_id}")
def read_user(email_id: EmailStr, name: str):
    record = airtable.get_record_by_email_and_name(email_id, name)

    if not record:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "id": record["id"],
        **record["fields"]
    }


# UPDATE
@app.put("/users/{email_id}")
def update_user(email_id: EmailStr, name: str, user: UserUpdate):
    record = airtable.get_record_by_email_and_name(email_id, name)

    if not record:
        raise HTTPException(status_code=404, detail="User not found")

    return airtable.update_user(record["id"], user.dict(exclude_unset=True))

# only partial update 
@app.patch("/users/{email_id}")
def update_user(email_id: EmailStr, name: str, user: UserUpdate):
    record = airtable.get_record_by_email_and_name(email_id, name)

    if not record:
        raise HTTPException(status_code=404, detail="User not found")

    return airtable.update_user(
        record["id"],
        user.dict(exclude_unset=True)
    )

# DELETE
@app.delete("/users/{email_id}")
def delete_user(email_id: EmailStr, name: str):
    record = airtable.get_record_by_email_and_name(email_id, name)

    if not record:
        raise HTTPException(status_code=404, detail="User not found")

    airtable.delete_user(record["id"])
    return {"message": "User deleted successfully"}
