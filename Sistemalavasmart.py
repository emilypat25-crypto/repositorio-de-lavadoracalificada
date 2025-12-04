# Se importan las clases hijas
from LavadoraEstandar import LavadoraEstandar
from LavadoraInteligente import LavadoraInteligente

# Se crea la clase sistema lava smart
class SistemaLavaSmart:
    # Se especifica los atributos que espera recibir esta clase
    #el metodo constructor es el que inicializa todo el sistema
    def __init__(self, tipo, kilos, tipo_ropa, estrato, potencia, wifi:bool, sensores:bool):
        # Se valida el tipo de lavadora ingresado en el atributo
        if tipo.lower() == "estandar":
            print("Lavadora estandar")
            # en caso el usuario haya escogido estandar, se define el atributo self.lavadora como estandar
            # Y utilizara los parametros de la calse hija lavadora estandar
            self.lavadora = LavadoraEstandar(kilos, tipo_ropa, estrato, potencia)
        elif tipo.lower() == "inteligente":
            print("Lavadora inteligente")
            # En caso tal el tipo de lavadora escodigo sea lavadora inteligente, se utilizara a la clase hija
            # Lavadora intelifente y utilizara los atributos de esta
            self.lavadora = LavadoraInteligente(kilos, tipo_ropa, estrato, potencia, wifi, sensores)

        else:
            print("tipo de lavadora no valido")

    # Se define el metodo ejecutar ciclo, que usara los metodos definidos en la clase padre e hijas en respectivo orden
    #polimorfismo
    def ejecutar_ciclo(self):
        print("Se ha iniciado el ciclo lava smart 🧼")

        self.lavadora.encender()
        self.lavadora._validar_kilos()
        # Se valida si el self.lavadora usara a la clase hija estandar o inteligente
        # donde en cada caso se llama a los respectivos metodos de cada una
        if self.lavadora == LavadoraEstandar:
            self.lavadora.detectar_tipo_ropa()
        elif self.lavadora == LavadoraInteligente:
            self.lavadora.detectar_tipo_ropa()
            self.lavadora.conectar_wifi()
        self.lavadora._llenar()
        self.lavadora.lavar() #polimorfismo dependiendo del objeto que llame  sea lavadora inteligente
        #o estandar se ejecuta  dependiendo de la necesidad de cada una 
        self.lavadora._enjuagar()
        self.lavadora._Fin()

        # Se le pregunta al cliente si quiere secar la ropa
        secar = input("Desea secar la ropa? si/no: ")
        if secar.lower() == "si":
            # en caso tal haya escogido que si procedera a ejecutar el metodo secar ropa y su respectivo audio
            self.lavadora._secar()
        else:
            print("No se seco la ropa")
#
        self.lavadora.ciclo_terminado()
        self.lavadora._mostrar_reporte_cliente()
        print("Ciclo Lava Smart finalizado")
        self.lavadora._Fin()
        