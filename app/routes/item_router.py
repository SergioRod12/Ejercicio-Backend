from fastapi import APIRouter
from app.models.item import Clientes, ItemCreateIn, ItemCreateOut
from app.routes.deps.db_session import SessionDep
from sqlmodel import Session, select
from sqlalchemy import or_, and_

items_router = APIRouter(prefix="/clientes", tags=["Clientes"])

@items_router.get("/")
def get_clientes(
    db: SessionDep
) -> list[Clientes]:
    statement = select(Clientes)
    result = db.exec(statement).all()
    return result

@items_router.get("/filtrado")
def get_clientes_filtrado(
    db: SessionDep,
    busqueda: str | None = None,
) -> list[Clientes]:
    statement = select(Clientes)

    if busqueda:
        palabras = busqueda.strip().split()
        condiciones = []

        for palabra in palabras:
            condiciones.append(
                or_(
                    Clientes.nombre.ilike(f"%{palabra}%"),
                    Clientes.apellidop.ilike(f"%{palabra}%"),
                    Clientes.apellidom.ilike(f"%{palabra}%"),
                )
            )
        statement = statement.where(and_(*condiciones))

    result = db.exec(statement).all()
    return result

@items_router.post("/")
def add_cliente(
    cliente: ItemCreateIn,
    db: SessionDep
) -> ItemCreateOut:
    db_cliente = Clientes(**cliente.model_dump())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return ItemCreateOut(
        id=db_cliente.id,
        nombre=db_cliente.nombre,
        apellidom=db_cliente.apellidom,
        apellidop=db_cliente.apellidop,
        email=db_cliente.email,
        edad=db_cliente.edad)