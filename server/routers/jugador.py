from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from server.routers.comun import bearer

router = APIRouter(tags=["Jugador"], dependencies=[Depends(bearer)])


class HistorialSalida(BaseModel):
    match_id: int = Field(examples=[7])
    opponent: str = Field(examples=["iker"])
    result: str = Field(examples=["victoria"], description="victoria o derrota")
    coins: int = Field(examples=[50])
    xp: int = Field(examples=[30])
    date: str = Field(examples=["2026-12-20"])


class EstadisticasSalida(BaseModel):
    games: int = Field(examples=[10])
    wins: int = Field(examples=[6])
    losses: int = Field(examples=[4])
    win_rate: float = Field(examples=[60.0], description="Porcentaje de victorias")


class ReglasSalida(BaseModel):
    content: str = Field(examples=["Reglas del juego\n1. Objetivo de la partida..."],
                         description="Texto de docs/reglas.md para la pantalla 'Reglas'")


@router.get("/history", response_model=list[HistorialSalida], summary="Historial de partidas")
def history():
    """*(Pendiente de implementar)*"""
    return [{"match_id": 7, "opponent": "iker", "result": "victoria", "coins": 50, "xp": 30,
             "date": "2026-12-20"}]


@router.get("/stats", response_model=EstadisticasSalida, summary="Estadísticas del jugador")
def stats():
    """*(Pendiente de implementar)*"""
    return {"games": 10, "wins": 6, "losses": 4, "win_rate": 60.0}


@router.get("/rules", response_model=ReglasSalida, summary="Reglas del juego")
def rules():
    """Sirve el documento de reglas de `docs/` para mostrarlo en el juego.
    *(Pendiente de implementar)*"""
    return {"content": "Reglas del juego\n1. Objetivo de la partida..."}
