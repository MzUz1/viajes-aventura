from dataclasses import dataclass


@dataclass
class Destino:
    nombre: str
    pais: str
    costo: float
    descripcion: str = ""
    id: int | None = None

    def __str__(self):
        return f"[{self.id}] {self.nombre} ({self.pais}) - ${self.costo:,.0f}"
