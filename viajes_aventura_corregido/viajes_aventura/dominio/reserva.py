from dataclasses import dataclass


@dataclass
class Reserva:
    cliente_id: int
    paquete_id: int
    fecha_reserva: str
    personas: int
    total: float
    estado: str = "confirmada"
    id: int | None = None
    paquete_nombre: str = ""
    cliente_nombre: str = ""

    def __str__(self):
        quien = f" | cliente: {self.cliente_nombre}" if self.cliente_nombre else ""
        return (f"[{self.id}] {self.paquete_nombre} | {self.personas} persona(s) | "
                f"total ${self.total:,.0f} | {self.fecha_reserva} | {self.estado}{quien}")
