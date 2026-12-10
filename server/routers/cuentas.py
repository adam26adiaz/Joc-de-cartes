from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from server.routers.comun import bearer

router = APIRouter(tags=["Cuentas"])


class CredencialesEntrada(BaseModel):
    username: str = Field(examples=["ainhoa"])
    password: str = Field(examples=["contraseña-segura"])


class UsuarioSalida(BaseModel):
    id: int = Field(examples=[1])
    username: str = Field(examples=["ainhoa"])
    coins: int = Field(examples=[200])


class TokenSalida(BaseModel):
    access_token: str = Field(examples=["eyJhbGciOi..."])
    token_type: str = "bearer"


class PerfilSalida(BaseModel):
    id: int = Field(examples=[1])
    username: str = Field(examples=["ainhoa"])
    role: str = Field(examples=["jugador"], description="jugador o admin")
    level: int = Field(examples=[3])
    xp: int = Field(examples=[120])
    xp_next_level: int = Field(examples=[300], description="XP necesaria para el siguiente nivel")
    coins: int = Field(examples=[350])


@router.post("/register", response_model=UsuarioSalida, status_code=201,
             summary="Registrar un usuario")
def register(datos: CredencialesEntrada):
    """Crea la cuenta con la contraseña cifrada y las monedas iniciales (200).
    Error 409 si el nombre de usuario ya existe. *(Pendiente de implementar)*"""
    return {"id": 1, "username": datos.username, "coins": 200}


@router.post("/login", response_model=TokenSalida, summary="Iniciar sesión")
def login(datos: CredencialesEntrada):
    """Devuelve un token JWT para usar en el resto de endpoints.
    Error 401 si las credenciales son incorrectas. *(Pendiente de implementar)*"""
    return {"access_token": "token-de-ejemplo"}


@router.get("/profile", response_model=PerfilSalida, summary="Ver mi perfil",
            dependencies=[Depends(bearer)])
def profile():
    """Nivel, XP y monedas del jugador que ha iniciado sesión. *(Pendiente de implementar)*"""
    return {"id": 1, "username": "ainhoa", "role": "jugador", "level": 3,
            "xp": 120, "xp_next_level": 300, "coins": 350}
