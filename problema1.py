

sesiones = [
    ["C001", 220, 12],
    ["C002", 45, 5],
    ["C003", 120, 6],
    ["C004", 200, 4],
    ["C005", 50, 2]
]

print("SISTEMA DE CLASIFICACIÓN DE COMPROMISO")
print("--------------------------------------")

# Función para clasificar el nivel de compromiso

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"

# Recorrer la matriz y mostrar los resultados

print("\nINFORME DE RESULTADOS")
print("---------------------")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Clasificación:", clasificacion)
    print("---------------------")
