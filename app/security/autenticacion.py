from fastapi import HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from dotenv import load_dotenv
import os

security = HTTPBasic()

load_dotenv()

USERNAME=os.getenv("API_USERNAME")
PASSWORD=os.getenv("API_PASSWORD")

def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    if credentials.username != USERNAME or credentials.password != PASSWORD:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    return credentials.username