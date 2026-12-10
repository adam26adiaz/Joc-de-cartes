from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from server.routers.comun import Rareza, bearer

router = APIRouter(tags=["Sobres y tienda"], dependencies=[Depends(bearer)])


class SobreTiendaSalida(BaseModel):
    pack_type_id: int = Field(examples=[1])
    collection_id: int = Field(examples=[1])
    collection_name: str = Field(examples=["Dragones"])
    price: int = Field(examples=[100])
    cards_per_pack: int = Field(examples=[5])
    probabilities: dict[str, int] = Field(
        examples=[{"comun": 70, "rara": 25, "epica": 5}],
        description="Porcentaje por rareza. Suma siempre 100.")


class CompraEntrada(BaseModel):
    pack_type_id: int = Field(examples=[1])
    quantity: int = Field(default=1, ge=1, le=10, examples=[1])


class CompraSalida(BaseModel):
    pack_ids: list[int] = Field(examples=[[55]])
    coins_left: int = Field(examples=[250])


class MiSobreSalida(BaseModel):
    pack_id: int = Field(examples=[55])
    collection_name: str = Field(examples=["Dragones"])


class CartaAbiertaSalida(BaseModel):
    card_id: int = Field(examples=[10])
    name: str = Field(examples=["Dragón de Fuego"])
    rarity: Rareza = "rara"
    image_path: str = Field(examples=["dragon-de-fuego.png"])
    is_new: bool = Field(description="True si el jugador no la tenía; False si es repetida")


class AperturaSalida(BaseModel):
    cards: list[CartaAbiertaSalida]


@router.get("/shop", response_model=list[SobreTiendaSalida], summary="Sobres en venta")
def shop():
    """Sobres disponibles, agrupables por colección. *(Pendiente de implementar)*"""
    return [{"pack_type_id": 1, "collection_id": 1, "collection_name": "Dragones", "price": 100,
             "cards_per_pack": 5, "probabilities": {"comun": 70, "rara": 25, "epica": 5}}]


@router.post("/shop/buy", response_model=CompraSalida, status_code=201,
             summary="Comprar sobres con monedas")
def buy(datos: CompraEntrada):
    """Resta las monedas y añade el sobre a *Mis sobres*, todo en una transacción.
    Error 400 si no hay monedas suficientes. *(Pendiente de implementar)*"""
    return {"pack_ids": [55], "coins_left": 250}


@router.get("/my-packs", response_model=list[MiSobreSalida], summary="Mis sobres sin abrir")
def my_packs():
    """*(Pendiente de implementar)*"""
    return [{"pack_id": 55, "collection_name": "Dragones"}]


@router.post("/packs/{pack_id}/open", response_model=AperturaSalida, summary="Abrir un sobre")
def open_pack(pack_id: int):
    """Elige las cartas según las probabilidades, las añade a la colección del jugador y marca
    cuáles son nuevas. Todo en una transacción. *(Pendiente de implementar)*"""
    return {"cards": [{"card_id": 10, "name": "Dragón de Fuego", "rarity": "rara",
                       "image_path": "dragon-de-fuego.png", "is_new": True}]}
