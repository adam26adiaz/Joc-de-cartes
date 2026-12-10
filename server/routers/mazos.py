from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from server.routers.comun import bearer

router = APIRouter(tags=["Mazos"], dependencies=[Depends(bearer)])


class MazoEntrada(BaseModel):
    name: str = Field(examples=["Mazo de fuego"])
    card_ids: list[int] = Field(examples=[[10, 11, 12]],
                                description="Ids de carta; una carta puede repetirse según docs/reglas.md")


class MazoSalida(BaseModel):
    id: int = Field(examples=[1])
    name: str = Field(examples=["Mazo de fuego"])
    card_ids: list[int] = Field(examples=[[10, 11, 12]])
    is_active: bool
    is_valid: bool = Field(description="Cumple el número de cartas y las copias máximas")
    errors: list[str] = Field(default=[], examples=[["El mazo debe tener 10 cartas"]])


_mazo = {"id": 1, "name": "Mazo de fuego", "card_ids": [10, 11, 12], "is_active": False,
         "is_valid": False, "errors": ["El mazo debe tener 10 cartas"]}


@router.get("/decks", response_model=list[MazoSalida], summary="Mis mazos")
def list_decks():
    """*(Pendiente de implementar)*"""
    return [_mazo]


@router.post("/decks", response_model=MazoSalida, status_code=201, summary="Crear un mazo")
def create_deck(datos: MazoEntrada):
    """Solo se pueden usar cartas que el jugador tiene. *(Pendiente de implementar)*"""
    return _mazo


@router.get("/decks/{deck_id}", response_model=MazoSalida, summary="Ver un mazo")
def get_deck(deck_id: int):
    """*(Pendiente de implementar)*"""
    return _mazo


@router.put("/decks/{deck_id}", response_model=MazoSalida, summary="Editar un mazo")
def update_deck(deck_id: int, datos: MazoEntrada):
    """*(Pendiente de implementar)*"""
    return _mazo


@router.delete("/decks/{deck_id}", status_code=204, summary="Borrar un mazo")
def delete_deck(deck_id: int):
    """*(Pendiente de implementar)*"""
    return None


@router.post("/decks/{deck_id}/activate", response_model=MazoSalida,
             summary="Elegir como mazo activo")
def activate_deck(deck_id: int):
    """Error 400 si el mazo no es válido (con el motivo en `errors`).
    *(Pendiente de implementar)*"""
    return {**_mazo, "is_active": True}
