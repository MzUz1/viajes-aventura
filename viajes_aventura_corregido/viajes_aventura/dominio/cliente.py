from dataclasses import dataclass


@dataclass
class Cliente:
    nombre: str
    email: str
    rol: str = "cliente"
    id: int | None = None

    @property
    def es_admin(self):
        return self.rol == "admin"
