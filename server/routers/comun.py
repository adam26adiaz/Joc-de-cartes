from typing import Literal

from fastapi.security import HTTPBearer

# Muestra el botón "Authorize" en Swagger (pegar el token del login).
# auto_error=False: de momento no se exige token; se activará al implementar el login (tarea 5).
bearer = HTTPBearer(auto_error=False)

Rareza = Literal["comun", "rara", "epica"]
