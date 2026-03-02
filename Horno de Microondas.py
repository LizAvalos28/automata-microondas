from enum import Enum

# Definición de estados
class Estado(Enum):
    STANDBY = 1
    PUERTA_ABIERTA = 2
    CONFIGURANDO = 3
    COCINANDO = 4
    FINALIZADO = 5


class Microondas:
    def __init__(self):
        self.estado = Estado.STANDBY

    def abrir_puerta(self):
        if self.estado in [Estado.STANDBY, Estado.COCINANDO]:
            self.estado = Estado.PUERTA_ABIERTA
            print("Puerta abierta")

    def cerrar_puerta(self):
        if self.estado == Estado.PUERTA_ABIERTA:
            self.estado = Estado.STANDBY
            print("Puerta cerrada")

    def presionar_botones(self):
        if self.estado == Estado.STANDBY:
            self.estado = Estado.CONFIGURANDO
            print("Configurando tiempo y potencia")

    def presionar_start(self):
        if self.estado == Estado.CONFIGURANDO:
            self.estado = Estado.COCINANDO
            print("Microondas cocinando...")

    def terminar_tiempo(self):
        if self.estado == Estado.COCINANDO:
            self.estado = Estado.FINALIZADO
            print("Tiempo terminado. Beep!")

    def reset(self):
        if self.estado == Estado.FINALIZADO:
            self.estado = Estado.STANDBY
            print("Microondas listo (Standby)")


# Simulación del autómata
if __name__ == "__main__":
    micro = Microondas()

    micro.presionar_botones()
    micro.presionar_start()
    micro.terminar_tiempo()
    micro.reset()
