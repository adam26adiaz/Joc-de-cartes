from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from server.routers.comun import Rareza, bearer

router = APIRouter(tags=["Colecciones y álbum"], dependencies=[Depends(bearer)])


class ColeccionSalida(BaseModel):
    id: int = Field(examples=[1])
    name: str = Field(examples=["Dragones"])
    total_cards: int = Field(examples=[30])


class CartaSalida(BaseModel):
    id: int = Field(examples=[10])
    name: str = Field(examples=["Dragón de Fuego"])
    rarity: Rareza = "rara"
    hp: int = Field(examples=[100], description="Puntos de vida (PV)")
    attack: int = Field(examples=[30])
    defense: int = Field(examples=[10])
    ability: str | None = Field(default=None, examples=["pendiente de definir"])
    image_path: str = Field(examples=["dragon-de-fuego.png"])
    collection_id: int = Field(examples=[1])


class CartaAlbumSalida(CartaSalida):
    owned: bool = Field(description="False: se muestra en silueta en el álbum")
    copies: int = Field(examples=[2], description="Copias que tiene el jugador")


class AlbumSalida(BaseModel):
    collection: ColeccionSalida
    owned_count: int = Field(examples=[12])
    cards: list[CartaAlbumSalida]


_carta = {"id": 10, "name": "Dragón de Fuego", "rarity": "rara", "hp": 100, "attack": 30,
          "defense": 10, "ability": None, "image_path": "dragon-de-fuego.png", "collection_id": 1}


@router.get("/collections", response_model=list[ColeccionSalida], summary="Listar colecciones")
def list_collections():
    """Todas las colecciones disponibles. *(Pendiente de implementar)*"""
    return [{"id": 1, "name": "Dragones", "total_cards": 30}]


@router.get("/collections/{collection_id}/cards", response_model=list[CartaSalida],
            summary="Cartas de una colección")
def collection_cards(collection_id: int):
    """Catálogo completo de la colección, con `image_path` para que el cliente descargue la imagen.
    *(Pendiente de implementar)*"""
    return [_carta]


@router.get("/album/{collection_id}", response_model=AlbumSalida,
            summary="Álbum del jugador en una colección")
def album(collection_id: int):
    """Cartas obtenidas y faltantes de la colección, y contador de progreso (por ejemplo 12/30).
    *(Pendiente de implementar)*"""
    return {"collection": {"id": 1, "name": "Dragones", "total_cards": 30}, "owned_count": 12,
            "cards": [{**_carta, "owned": True, "copies": 2}]}
