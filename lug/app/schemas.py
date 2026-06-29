from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str

class UsuarioResponse(BaseModel):
    email: str

class UsuarioCreate(BaseModel):
    email: str
    password: str

class ProductoCreate(BaseModel):
    nombre: str

class ProductoResponse(BaseModel):
    nombre: str
