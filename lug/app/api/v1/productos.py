from app.crud import obtener_productos, crear_producto, actualizar_producto, eliminar_producto
from app.deps.deps import get_db, require_admin
from fastapi import APIRouter, Depends, HTTPException
from app.schemas import ProductoCreate, ProductoResponse
from sqlalchemy.orm import Session

api_router = APIRouter()

@api_router.get("/", response_model=list[ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    return obtener_productos(db)

@api_router.post("/", response_model=ProductoCreate, dependencies=[Depends(require_admin)])
def agregar_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    return crear_producto(db, producto)

@api_router.put("/{id}", response_model=ProductoCreate, dependencies=[Depends(require_admin)])
def actualizar_prod(id: int, datos: ProductoCreate, db: Session = Depends(get_db)):
    producto = actualizar_producto(db, id, datos)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@api_router.delete("/{id}", dependencies=[Depends(require_admin)])
def eliminar_prod(id: int, db: Session = Depends(get_db)):
    producto = eliminar_producto(db, id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"mensaje": "Producto eliminado"}
