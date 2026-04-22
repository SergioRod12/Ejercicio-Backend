from sqlmodel import SQLModel, Field

class ItemBase(SQLModel):
    nombre: str = Field()
    apellidom: str = Field()
    apellidop: str = Field()
    email: str = Field()
    edad: int = Field()

class ItemCreateIn(ItemBase): ...

class ItemCreateOut(SQLModel):
    id: int = Field()
    nombre: str = Field()
    apellidom: str = Field()
    apellidop: str = Field()
    email: str = Field()
    edad: int = Field()

class Clientes(ItemBase, table=True):
    id: int = Field(primary_key=True)