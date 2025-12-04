# Se llaman a las librerias
import winsound
from LavadoraBase import Lavadorabase
import os

# Se define la variable que contrendra la ruta del audio
lavado = os.path.join(os.path.dirname(__file__), "sonidos", "lavando.wav")

# Se crea la clase hija lavadora inteligente que heredara a la clase padre lavadora base
class LavadoraInteligente(Lavadorabase):

    # Se crea la clase constructo indicando que parametros solicitara
    def __init__(self, kilos, tipo_ropa, estrato, potencia, wifi:bool, sensores:bool):
        # Se indica que atributos se desean heredar de la clase padre
        super().__init__(kilos, tipo_ropa, estrato, potencia)
        self._wifi = wifi
        self._sensores = sensores

    # Se define la función detectar tipo topa que inicamente validara si el sensor esta activo o no
    # y en base a esto mostrar un mensaje indicando que los sensores se acoplaron al tipo de ropa ingresado
    def detectar_tipo_ropa(self):
        if self._sensores:
            print("sensores activos para: ", self._tipo_ropa)
        else:
            print("los sensores estan desactivados")

    # Se define la función conectar wifi donde unicamente imprimira un mensaje acorde a la selección del usuario
    def conectar_wifi(self):
        if self._wifi == True:
            print("Se ha activado el wifi 🌐, se enviaran reportes")
        else:
            print("El wifi no se ha desactivado, no se enviaran reportes")

    # Se define la función abstracta lavar, creada en la clase padre
    def lavar(self):
        print("lavando en modo INTELIGENTE")
        winsound.PlaySound(lavado, winsound.SND_FILENAME)

    # def apagar(self):
    #     try:
    #         if hasattr(self, '_Fin') and callable(getattr(self, '_Fin')):
    #             self._Fin()
    #     except Exception:
    #         #no deja que un error detenga el apagado
    #         pass