from fastapi import FastAPI, HTTPException
from database import get_connection, create_table
from models import Lead

app = FastAPI(title="FastAPI + Filess MySQL CRUD")

create_table()

@app.post("/leads")
def create_lead(lead: Lead):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO leads (name, email, industry, status)
        VALUES (%s, %s, %s, %s)
        """,
        (lead.name, lead.email, lead.industry, lead.status)
    )

    conn.commit()
    conn.close()
    return {"message": "Lead created successfully"}

@app.get("/leads/{lead_id}")
def get_lead_by_id(lead_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM leads WHERE id = %s",
        (lead_id,)
    )

    row = cursor.fetchone()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Lead not found")

    return row

@app.put("/leads/{lead_id}")
def update_lead(lead_id: int, lead: Lead):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE leads
        SET name=%s, email=%s, industry=%s, status=%s
        WHERE id=%s
        """,
        (lead.name, lead.email, lead.industry, lead.status, lead_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Lead not found")

    conn.close()
    return {"message": "Lead updated successfully"}

@app.delete("/leads/{lead_id}")
def delete_lead(lead_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM leads WHERE id = %s",
        (lead_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Lead not found")

    conn.close()
    return {"message": "Lead deleted successfully"}
