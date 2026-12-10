from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from server.routers.comun import Rareza, bearer

# Todas las rutas /admin exigen rol administrador (tarea 28).
router = APIRouter(prefix="/admin", tags=["Panel admin"], dependencies=[Depends(bearer)])


class ColeccionEntrada(BaseModel):
    name: str = Field(examples=["Dragones"])


class ColeccionAdminSalida(BaseModel):
    id: int = Field(examples=[1])
    name: str = Field(examples=["Dragones"])
    total_cards: int = Field(examples=[30])


class CartaEntrada(BaseModel):
    name: str = Field(examples=["Dragón de Fuego"])
    collection_id: int = Field(examples=[1])
    rarity: Rareza = "rara"
    hp: int = Field(ge=1, le=300, examples=[100])
    attack: int = Field(ge=0, le=100, examples=[30])
    defense: int = Field(ge=0, le=100, examples=[10])
    ability: str | None = Field(default=None, examples=["pendiente de definir"])
    image_path: str | None = Field(default=None, examples=["dragon-de-fuego.png"])


class CartaAdminSalida(CartaEntrada):
    id: int = Field(examples=[10])


class BalanceCartaSalida(BaseModel):
    card_id: int = Field(examples=[10])
    name: str = Field(examples=["Dragón de Fuego"])
    usage_pct: float = Field(examples=[35.5], description="% de partidas en las que se usa")
    win_pct: float = Field(examples=[52.1], description="% de victorias cuando se usa")


class MetricasSalida(BaseModel):
    registered_users: int = Field(examples=[40])
    active_users: int = Field(examples=[18])
    matches_per_day: dict[str, int] = Field(examples=[{"2026-12-20": 12}])
    packs_opened: int = Field(examples=[85])
    coins_in_circulation: int = Field(examples=[12400])
    average_level: float = Field(examples=[3.4])


class UsuarioAdminSalida(BaseModel):
    id: int = Field(examples=[1])
    username: str = Field(examples=["ainhoa"])
    role: str = Field(examples=["jugador"])
    level: int = Field(examples=[3])
    coins: int = Field(examples=[350])


_carta = {"id": 10, "name": "Dragón de Fuego", "collection_id": 1, "rarity": "rara", "hp": 100,
          "attack": 30, "defense": 10, "ability": None, "image_path": "dragon-de-fuego.png"}


@router.get("/collections", response_model=list[ColeccionAdminSalida], summary="Listar colecciones")
def admin_list_collections():
    """*(Pendiente de implementar)*"""
    return [{"id": 1, "name": "Dragones", "total_cards": 30}]


@router.post("/collections", response_model=ColeccionAdminSalida, status_code=201,
             summary="Crear colección")
def admin_create_collection(datos: ColeccionEntrada):
    """*(Pendiente de implementar)*"""
    return {"id": 1, "name": datos.name, "total_cards": 0}


@router.put("/collections/{collection_id}", response_model=ColeccionAdminSalida,
            summary="Editar colección")
def admin_update_collection(collection_id: int, datos: ColeccionEntrada):
    """*(Pendiente de implementar)*"""
    return {"id": collection_id, "name": datos.name, "total_cards": 30}


@router.delete("/collections/{collection_id}", status_code=204, summary="Borrar colección")
def admin_delete_collection(collection_id: int):
    """*(Pendiente de implementar)*"""
    return None


@router.get("/cards", response_model=list[CartaAdminSalida], summary="Listar cartas")
def admin_list_cards():
    """*(Pendiente de implementar)*"""
    return [_carta]


@router.post("/cards", response_model=CartaAdminSalida, status_code=201, summary="Dar de alta una carta")
def admin_create_card(datos: CartaEntrada):
    """Valida los rangos de PV, ataque y defensa. La subida de la imagen se añadirá en la tarea 28.
    *(Pendiente de implementar)*"""
    return {**datos.model_dump(), "id": 10}


@router.put("/cards/{card_id}", response_model=CartaAdminSalida, summary="Editar una carta")
def admin_update_card(card_id: int, datos: CartaEntrada):
    """Guarda el histórico de cambios de estadísticas. *(Pendiente de implementar)*"""
    return {**datos.model_dump(), "id": card_id}


@router.delete("/cards/{card_id}", status_code=204, summary="Dar de baja una carta")
def admin_delete_card(card_id: int):
    """*(Pendiente de implementar)*"""
    return None


@router.get("/balance", response_model=list[BalanceCartaSalida], summary="Balance de cartas")
def admin_balance():
    """% de uso y de victoria de cada carta. *(Pendiente de implementar)*"""
    return [{"card_id": 10, "name": "Dragón de Fuego", "usage_pct": 35.5, "win_pct": 52.1}]


@router.get("/metrics", response_model=MetricasSalida, summary="Métricas de usuarios")
def admin_metrics():
    """*(Pendiente de implementar)*"""
    return {"registered_users": 40, "active_users": 18, "matches_per_day": {"2026-12-20": 12},
            "packs_opened": 85, "coins_in_circulation": 12400, "average_level": 3.4}


@router.get("/users", response_model=list[UsuarioAdminSalida], summary="Listar usuarios")
def admin_users(search: str | None = None):
    """Con búsqueda opcional por nombre de usuario. *(Pendiente de implementar)*"""
    return [{"id": 1, "username": "ainhoa", "role": "jugador", "level": 3, "coins": 350}]
