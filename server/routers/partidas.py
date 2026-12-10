from typing import Literal

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from server.routers.comun import bearer

router = APIRouter(tags=["Partidas"], dependencies=[Depends(bearer)])

EstadoPartida = Literal["esperando", "en_curso", "terminada", "abandonada"]


class NuevaPartidaEntrada(BaseModel):
    opponent_username: str | None = Field(
        default=None, examples=["iker"],
        description="Si se indica, se reta a ese jugador. Si no, la partida queda abierta.")


class PartidaResumenSalida(BaseModel):
    id: int = Field(examples=[7])
    status: EstadoPartida = "en_curso"
    opponent: str | None = Field(default=None, examples=["iker"])
    your_turn: bool = Field(description="True si te toca jugar (indicador de 'Mis partidas')")
    last_update: str = Field(examples=["2026-12-20T18:30:00"])


class CartaEnJuego(BaseModel):
    card_id: int = Field(examples=[10])
    name: str = Field(examples=["Dragón de Fuego"])
    hp: int = Field(examples=[100], description="PV actuales de la carta")
    attack: int = Field(examples=[30])
    defense: int = Field(examples=[10])


class JugadorPropioEstado(BaseModel):
    hp: int = Field(examples=[100])
    hand: list[CartaEnJuego]
    field: list[CartaEnJuego]
    deck_count: int = Field(examples=[6])


class RivalEstado(BaseModel):
    hp: int = Field(examples=[100])
    hand_count: int = Field(examples=[4], description="Solo el número: la mano del rival está oculta")
    field: list[CartaEnJuego]
    deck_count: int = Field(examples=[6])


class BuffOpcion(BaseModel):
    id: int = Field(examples=[1])
    name: str = Field(examples=["Fuerza"])
    description: str = Field(examples=["+5 de ataque a una carta en juego"])
    rarity: str = Field(examples=["comun"])


class PartidaEstadoSalida(BaseModel):
    id: int = Field(examples=[7])
    status: EstadoPartida = "en_curso"
    your_turn: bool
    round: int = Field(examples=[3])
    you: JugadorPropioEstado
    opponent: RivalEstado
    pending_buffs: list[BuffOpcion] = Field(
        default=[], description="Si hay 3 buffs, hay que elegir 1 antes de actuar")
    active_buffs: list[BuffOpcion] = []
    winner: str | None = Field(default=None, examples=["ainhoa"])
    result: dict | None = Field(
        default=None, examples=[{"coins": 50, "xp": 30, "level_up": False}],
        description="Solo cuando la partida ha terminado")


class AccionEntrada(BaseModel):
    action: Literal["play_card", "attack", "end_turn"]
    card_id: int | None = Field(default=None, examples=[10],
                                description="Carta que se juega o con la que se ataca")
    target_card_id: int | None = Field(default=None, examples=[22],
                                       description="Carta rival atacada. Vacío = atacar al jugador (solo si el rival no tiene cartas en juego)")


class BuffEntrada(BaseModel):
    buff_id: int = Field(examples=[1])


_carta = {"card_id": 10, "name": "Dragón de Fuego", "hp": 100, "attack": 30, "defense": 10}
_estado = {
    "id": 7, "status": "en_curso", "your_turn": True, "round": 3,
    "you": {"hp": 100, "hand": [_carta], "field": [], "deck_count": 6},
    "opponent": {"hp": 100, "hand_count": 4, "field": [], "deck_count": 6},
    "pending_buffs": [], "active_buffs": [], "winner": None, "result": None,
}


@router.post("/matches", response_model=PartidaResumenSalida, status_code=201,
             summary="Crear una partida")
def create_match(datos: NuevaPartidaEntrada):
    """Usa el mazo activo del jugador. Error 400 si no hay mazo activo válido.
    *(Pendiente de implementar)*"""
    return {"id": 7, "status": "esperando", "opponent": datos.opponent_username,
            "your_turn": False, "last_update": "2026-12-20T18:30:00"}


@router.get("/matches", response_model=list[PartidaResumenSalida], summary="Mis partidas")
def my_matches():
    """*(Pendiente de implementar)*"""
    return [{"id": 7, "status": "en_curso", "opponent": "iker", "your_turn": True,
             "last_update": "2026-12-20T18:30:00"}]


# IMPORTANTE: /matches/open va antes que /matches/{match_id}, o FastAPI tomaría "open" como un id.
@router.get("/matches/open", response_model=list[PartidaResumenSalida],
            summary="Partidas abiertas para unirse")
def open_matches():
    """*(Pendiente de implementar)*"""
    return [{"id": 8, "status": "esperando", "opponent": None, "your_turn": False,
             "last_update": "2026-12-20T18:00:00"}]


@router.get("/matches/{match_id}", response_model=PartidaEstadoSalida,
            summary="Estado de una partida")
def get_match(match_id: int):
    """El cliente lo consulta cada pocos segundos. La mano del rival no se envía.
    *(Pendiente de implementar)*"""
    return _estado


@router.post("/matches/{match_id}/join", response_model=PartidaResumenSalida,
             summary="Unirse a una partida")
def join_match(match_id: int):
    """Al unirse el segundo jugador, el servidor inicializa el motor. *(Pendiente de implementar)*"""
    return {"id": match_id, "status": "en_curso", "opponent": "iker", "your_turn": False,
            "last_update": "2026-12-20T18:30:00"}


@router.post("/matches/{match_id}/action", response_model=PartidaEstadoSalida,
             summary="Jugar una acción")
def play_action(match_id: int, datos: AccionEntrada):
    """El motor valida la acción y guarda el estado. Error 400 si es ilegal y 403 si no es tu turno.
    *(Pendiente de implementar)*"""
    return _estado


@router.post("/matches/{match_id}/buff", response_model=PartidaEstadoSalida,
             summary="Elegir un buff")
def choose_buff(match_id: int, datos: BuffEntrada):
    """Elige 1 de los 3 buffs pendientes al inicio de la ronda. *(Pendiente de implementar)*"""
    return _estado
