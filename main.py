from Sistemalavasmart import SistemaLavaSmart

def main():
    print("Menu de Lavadora 🧼. \nPor favor seleccione una opción ✔")
    while True:
        # Se solicita tipo de lavadora
        try:
            tipo = input("\nIngrese el tipo de lavadora 🧺: (estandar/inteligente) ").lower()
            # Se valida y se genera el raise error en caso tal haya ingresado una opción invalida
            if tipo not in ["estandar","inteligente"]: raise ValueError
            # Si ingreso el dato correcto romintepe el while
            break
        except (ValueError,TypeError): 
            print("Ingresaste una opción invalida, intentalo nuevamente")
    
    while True:
        # Se solicita kilos a lavar
        try:
            kilos = float(input("\nIngrese los kilos de ropa (5-40): "))
            # Se valida y se genera el raise error en caso tal haya ingresado una opción invalida
            if not (4<=kilos<=40): raise ValueError
            # Si ingreso el dato correcto rompe el while
            break
        except (ValueError, TypeError):
            print("Ingresaste una valor invalido, intentalo nuevamente")
    
    while True:
        # Se crea diccionario que contrenda por cada numero un valor
        prendas = {1:"vestido",2:"pijama",3:"interior",4:"otro"}
        try:
            # Se solicita que ingrese un numero
            pregunta_tipo = int(input("\nIngrese el tipo de ropa que desea lavar (1: vestido, 2: pijama, 3: interior, 4: otro): "))
            # Valida que el numero este dentro de 1 y 4
            if not (1<=pregunta_tipo<=4): raise ValueError
            # Se le asinga a tipo ropa el diccionario con el numero / opción que el usuario ingreso en pregunta tipo
            tipo_ropa = prendas[pregunta_tipo]
            break
        except (TypeError, ValueError):
            # Manejo de errores
            print("Ingresaste una valor invalido")

    while True:
        # Se solicita estrato
        try:
            estrato = int(input("\nIngrese el estrato (1-5): "))
            # Se valida que este dentro del rango esperado
            if not (1<=estrato<=5): raise ValueError
            break
        except (TypeError, ValueError):
            print("Ingresaste un valor invalido")
    
    while True:
        # Se solicita la potencia
        try:
            potencia = float(input("\nIngrese la potencia de la lavadora en kwh: "
                                  "\n ----------------------------------------" ))
            # Se valida que no sea menor o igual a 0
            if potencia <= 0: raise ValueError
            break
        except (TypeError, ValueError):
            print("Ingresaste un valor invalido")
    
    wifi = False # valor por defecto
    sensores = False
    if tipo == "inteligente":
        wifi_pregunta = None
        sensores_pregunta = None
        while True:
            # preguntar wifi hasta que sea valido
            if wifi_pregunta not in ["si","no"]:
                try: 
                    wifi_pregunta = input("\nLa lavadora tiene conexion wifi? si/no: ").lower() #.lower() para estandarizar
                    # Validar que la respuesta sea si o no
                    if wifi_pregunta not in ["si","no"]: raise ValueError 
                    # Asignar valor booleano a wifi
                    wifi = True if wifi_pregunta == "si" else False
                    # Si la respuesta es si, wifi sera True, de lo contrario False
                except (ValueError,TypeError):
                    # Manejo de errores
                    print("Ingresaste un valor invalido")
                    # Reiniciar la pregunta
                    wifi_pregunta = None
                    continue
            # preguntar sensores hasta que sea valido
            if sensores_pregunta not in ["si","no"]:
                try:
                    # Preguntar al usuario sobre los sensores
                    sensores_pregunta = input("\nDesea usar los sensores? si/no: ").lower()
                    # Validar que la respuesta sea si o no
                    if sensores_pregunta not in ["si","no"]: raise ValueError
                    # Asignar valor booleano a sensores
                    sensores = True if sensores_pregunta == "si" else False
                    # Si la respuesta es si, sensores sera True, de lo contrario False
                except (ValueError,TypeError):
                    # Manejo de errores
                    print("Ingresaste un valor invalido")
                    # Reiniciar la pregunta
                    sensores_pregunta = None
                    continue
                # Romper el ciclo si ambas respuestas son validas
            if wifi_pregunta in ["si","no"] and sensores_pregunta in ["si","no"]:
                break
    else:
        wifi= False
        sensores = False
        # Crear instancia de SistemaLavaSmart con los parametros recolectados
    sistema_lava_smart = SistemaLavaSmart(tipo, kilos, tipo_ropa, estrato, potencia, wifi, sensores)
    sistema_lava_smart.ejecutar_ciclo()
    
if __name__ == "__main__":
    main()
# ...existing code...