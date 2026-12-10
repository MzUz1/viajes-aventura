from dataclasses import dataclass, field

from dominio.destino import Destino


@dataclass
class Paquete:
    nombre: str
    fecha_inicio: str
    fecha_fin: str
    cupos: int
    precio: float
    destinos: list[Destino] = field(default_factory=list)
    id: int | None = None

    def __str__(self):
        lugares = ", ".join(d.nombre for d in self.destinos) or "sin destinos"
        return (f"[{self.id}] {self.nombre} | {self.fecha_inicio} a {self.fecha_fin} | "
                f"cupos: {self.cupos} | ${self.precio:,.0f} por persona | {lugares}")
