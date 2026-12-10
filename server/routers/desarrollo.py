from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/dev", tags=["Desarrollo"])


class MonedasEntrada(BaseModel):
    username: str = Field(examples=["ainhoa"])
    amount: int = Field(examples=[500])


class MonedasSalida(BaseModel):
    username: str = Field(examples=["ainhoa"])
    coins: int = Field(examples=[850])


@router.post("/give-coins", response_model=MonedasSalida, summary="Dar monedas (solo desarrollo)")
def give_coins(datos: MonedasEntrada):
    """Solo disponible en modo debug (tarea 8). *(Pendiente de implementar)*"""
    return {"username": datos.username, "coins": 850}
