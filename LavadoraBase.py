# Se importa librerias de Abstractmethod, winsound, para el sonido y os para el enrutamiento del audio
from abc import ABC, abstractmethod
import winsound
import os

# Se crean variables que almacenen las rutas
encendido = os.path.join(os.path.dirname(__file__), "sonidos", "sonido-encendido.wav")
lavado = os.path.join(os.path.dirname(__file__), "sonidos", "lavando.wav")
llenar = os.path.join(os.path.dirname(__file__), "sonidos", "llenar.wav")
secar = os.path.join(os.path.dirname(__file__), "sonidos", "secar.wav")
enjuagar = os.path.join(os.path.dirname(__file__), "sonidos", "enjuagar.wav")
Fin = os.path.join(os.path.dirname(__file__), "sonidos", "Fin.wav")

# Se crea la clase padre
class Lavadorabase (ABC):
    # Se define la constructo donde se pide kilos, tipo de ropa, estrato y potencia
    def __init__(self, kilos:int, tipo_ropa:str, estrato:int, potencia:float):
        # Se definen los atributos en base al enunciado
        self._kilos = kilos
        self._tipo_ropa = tipo_ropa
        self.__estado = False #privado
        self._tiempo_lavado = 20
        self._precio_kilo = 10000
        self._aumento_especial = 0.05
        self._iva = 0.19
        self._potencia_kw = potencia
        self._estrato = estrato
        self._lleno = False
        

    # Se crea el primer metodo para enceder la lavadora
    def encender(self):
        # Se valida si la lavadora ya estaba encendida o no
        if not self.__estado:
            self.__estado = True
            # Si no esta encendida se ejecuta el audio de encendido
            winsound.PlaySound(encendido, winsound.SND_FILENAME)
            print("lavadora encendida")
        else:
            print("la lavadora ya esta encendida")

    # Se crea el metodo validar
    def _validar_kilos(self):
        try:
            # Se valida los rangos permitidos en base a lo comentado por el enunciado
            if self._kilos < 5 or self._kilos > 40:
                # Se genera un error tipo value error en caso de que ingrese un numero fuera de los limites
                raise ValueError ("error kilos fuera de rango permitido")
            # retorna los kilos
                return self._kilos
            else:
                print ("Los kilos estan dentro del rango permitido")
        except (ValueError, TypeError):
            # Se define el escenario para cuando se presente un error tipo value error o type error
            print("error en el tipo de dato de kilos")
            return None

    # Se define la función llenar
    def _llenar(self):
        # Se valida si la lavadora ya esta llena
        if self._lleno == False:
            print("llenando lavadora por favor espera")
            
            # en caso tal la lavadora no este llena muestra el mensaje y reproduce el audio
            winsound.PlaySound(llenar, winsound.SND_FILENAME)
            # Se cambia el estado de lleno a true, por si se intenta llenar nuevamente
            self._lleno = True
        else:
            print("la lavadora ya estaba llena")
            
    
# ...existing code...
    # def _Fin(self):
    #     # ...existing code...
    #     try:
    #         # Reemplazo de la llamada que usaba la variable no definida 'Fin'
    #         # winsound.PlaySound(Fin, winsound.SND_FILENAME)
    #         # Usar MessageBeep para no depender de un archivo externo
    #         winsound.MessageBeep()
    #     except Exception:
    #         # evitar que un fallo en el sonido detenga la aplicación
    #         pass
# ...existing code...        

    # se define el metodo abstracto que usaran las clases hijas
    @abstractmethod
    def lavar(self):
        pass

    # Se define el metodo enjuagar que unicamente reproducira el audio
    def _enjuagar(self):
        print("Se esta enjuagando la ropa")
        winsound.PlaySound(enjuagar, winsound.SND_FILENAME)

    def _secar(self):
        print("Se esta secando la ropa")
        winsound.PlaySound(secar, winsound.SND_FILENAME)
        
    def _Fin(self):
        print("Ciclo finalizado")
        winsound.PlaySound(Fin, winsound.SND_FILENAME)

    # Se define el meotod calcular costos como privado
    def __calcular_costos(self):
        try:
            # Se define el costo base
            costo_base = self._kilos * self._precio_kilo

            # Se valida el tipo de ropa ingresado en el atributo tipo ropa
            if "interior" in self._tipo_ropa.lower() or "pijama" in self._tipo_ropa.lower() or "vestido" in self._tipo_ropa.lower():
                # en caso tal sea alguno de los anteriores se le aplicara al costo base el aumento especial por las prendas
                costo_aumentado = costo_base * (1 + self._aumento_especial)
            else:
                # Se define el costo aumentado como 0 si no hay prendas especiales
                costo_aumentado = 0
            # Se define el subtotal (sin iva)
            subtotal = costo_base + costo_aumentado
            # Se calcula el iva del subtotal
            iva = subtotal * self._iva
            # Se obtiene el valor de utilidad mencionado en el enunciado
            utilidad = subtotal * 0.30
            # Se calcula total a pagar por un usuario
            total = subtotal + iva + utilidad
            # diccionario
            return {
                # Se definen los parametros y los valores que se almacenaran en cada uno
                "costo_kilo": self._precio_kilo,
                "costo_base": costo_base,
                "aumento": costo_aumentado,
                "iva": iva,
                "utilidad": utilidad,
                "total": total
            }
        # En caso tal se haya generado algun error de tipo type error en el bloque anterior mostrara el mensaje error al calcular costos
        except TypeError:
            print("error en el calculo de costos")

    # Se define la función calcular energia
    def __calcular_energia(self):
        # Se calcula los kwh en base a la potencia ingresada por el usuario y el tiempo de lavado
        kwh_operacion = self._potencia_kw * (self._tiempo_lavado / 60)

        # Se genera el for each de python, indicando el parametro a validar
        match self._estrato:
            # Se ingresan las opciones y el procedo a ejecutar en cada una
            case 1:
                precio_estrato = 867.8
            case 2: 
                precio_estrato = 867.8
            case 3:
                precio_estrato = 737.6
            case 4:
                precio_estrato = 867.8
            case 5:
                precio_estrato = 1041

        # Se define costo
        costo = kwh_operacion * precio_estrato
        # Se parametriza otro diccionario con sus parametros y valores a almacenar
        return {
            "kwh": kwh_operacion,
            "costo_energia": costo
        }

    # Se define el metodo mostrar reporte que traera toda la información calculada anteriormente, de forma detallada
    def _mostrar_reporte_cliente(self):
        # Se define las variables que almacenarar los return de cada metodo
        datos_costo = self.__calcular_costos()
        datos_energia = self.__calcular_energia()

        return print("-------------------------------\n"
                # Reporte de lavado
                "Reporte de lavado\n"
                f"kilos lavados: {self._kilos}\n"
                f"tipo de ropa: {self._tipo_ropa}\n"
                # Se especifica la variable y la parte del diccionario que se desea extraer
                f"costo por kilo: {datos_costo['costo_kilo']}\n"
                f"subtotal sin iva: {datos_costo['costo_base']}\n"
                f"aumento especial: {datos_costo['aumento']}\n"
                f"iva: {datos_costo['iva']}\n"
                f"utilidad del empresario: {datos_costo['utilidad']}\n"
                f"total a pagar: {datos_costo['total']}\n"
                f"kwh consumidos: {datos_energia['kwh']}\n"
                f"costo energia: {datos_energia['costo_energia']}")
        
    # Se define metodo de ciclo terminado que unicamente mostrara un mensaje
    def ciclo_terminado(self):
        return ("ciclo finalizado gracias por usar lava smart")