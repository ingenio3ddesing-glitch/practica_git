from datetime import datetime

def saludar():
    print("Hola, estoy aprendiendo Git")


def despedir():
    print("Hasta pronto")


def mostrar_estado():
    print("Programa estable y en desarrollo")
    
def mostrar_version():
    print("Versión de desarrollo")


def mostrar_mensaje_principal():
    print("Versión estable del programa")


def mostrar_mensaje_desarrollo():
    print("Nueva funcionalidad en desarrollo")
    
def mostrar_mensaje_colaborador():
    print("Cambio realizado por el desarrollador B")
    
def mostrar_fecha_ejecucion():
    fecha_actual = datetime.now()
    fecha_formateada = fecha_actual.strftime("%d/%m/%Y")
    print(f"Fecha de ejecución: {fecha_formateada}")

saludar()
despedir()
mostrar_estado()
mostrar_version()
mostrar_mensaje_principal()
mostrar_mensaje_desarrollo()
mostrar_mensaje_colaborador()
mostrar_fecha_ejecucion()
