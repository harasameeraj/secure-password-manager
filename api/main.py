from fastapi import FastAPI, HTTPException, Depends, Header, Query
from typing import List, Optional
import storage  # uses your existing storage.py
import auth     # uses your existing auth.py

app = FastAPI(title="Secure Password Manager API", version="0.1.0")

# --- master password dependency (uses auth.verify_master_password from your auth.py) ---
def require_master(x_master_password: Optional[str] = Header(None)):
    if x_master_password is None:
        raise HTTPException(status_code=401, detail="Missing X-Master-Password header")
    if not auth.verify_master_password(x_master_password):
        raise HTTPException(status_code=403, detail="Invalid master password")
    return x_master_password

# --- Add an entry ---
@app.post("/api/v1/entries")
def add_entry(payload: dict, master: str = Depends(require_master)):
    """
    JSON body: { "app": "Gmail", "username": "you@gmail.com", "password": "abc123" }
    Header: X-Master-Password: <your master password>
    """
    try:
        app_name = payload["app"]
        username = payload["username"]
        pwd = payload["password"]
    except KeyError:
        raise HTTPException(status_code=400, detail="Missing keys. Required: app, username, password")

    # reuse existing storage.save_password
    storage.save_password(app_name, username, pwd)
    return {"status": "ok", "message": "Saved"}

# --- List all entries ---
@app.get("/api/v1/entries", response_model=List[dict])
def list_entries(master: str = Depends(require_master)):
    """
    Header: X-Master-Password: <your master password>
    """
    rows = storage.load_passwords()  # returns list of tuples (app, user, pwd)
    return [{"app": r[0], "username": r[1], "password": r[2]} for r in rows]

# --- Search entries by app name (NEW) ---
@app.get("/api/v1/entries/search", response_model=List[dict])
def search_entries(q: str = Query(..., description="search term for app name"),
                   master: str = Depends(require_master)):
    """
    Query param: q (string) — partial match against app name
    Header: X-Master-Password: <your master password>
    """
    rows = storage.load_passwords()
    results = [
        {"app": r[0], "username": r[1], "password": r[2]}
        for r in rows
        if q.lower() in r[0].lower()
    ]
    return results
