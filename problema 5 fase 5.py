
recursos = [
    ["Ana", 8, 9, 8, 8, 9],
    ["Luis", 7, 8, 8, 7, 8],
    ["Marta", 10, 9, 9, 8, 10],
    ["Carlos", 6, 7, 8, 7, 6]
]


def calcular_jornada(recurso):
    nombre = recurso[0]
    horas = recurso[1:]

    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total_horas, clasificacion


print("REPORTE SEMANAL DE HORAS\n")

for recurso in recursos:
    nombre, total, clasificacion = calcular_jornada(recurso)

    print(f"Recurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 30)