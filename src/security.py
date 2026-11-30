from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader

from src.config import settings

api_key_header=APIKeyHeader(name='X-API-KEY', auto_error=False)

def verify_api_key(api_key:str|None=Depends(api_key_header)):
    if api_key!=settings.api_key:
        raise HTTPException(status_code=401,detail="Invalid API Key")
    return api_key