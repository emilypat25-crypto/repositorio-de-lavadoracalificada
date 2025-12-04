# Se importan librerias
import winsound
from LavadoraBase import Lavadorabase
import os

# Se define variable que almacenara la ruta del audio
lavado = os.path.join(os.path.dirname(__file__), "sonidos", "lavando.wav")

# Se crea la clase hija que usar como base a lavadorabase 
class LavadoraEstandar(Lavadorabase):

    # Utiliza el metodo abstracto definido en la clase padre
    def lavar(self):
        print("lavando en modo ESTANDAR")
        winsound.PlaySound(lavado, winsound.SND_FILENAME)
