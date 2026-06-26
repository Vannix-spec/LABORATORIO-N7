def calcular_promedio(nota1, nota2, nota3):
    promedio = (nota1 + nota2 + nota3) / 3
    return promedio

def obtener_estado(promedio):
    if promedio >= 13:
        return "Aprobado"
    else:
        return "Desaprobado"

nombre = input("Ingrese el nombre del alumno: ")

nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

promedio = calcular_promedio(nota1, nota2, nota3)

estado = obtener_estado(promedio)

print("\n----- RESULTADO -----")
print("Alumno:", nombre)
print("Promedio:", round(promedio, 2))
print("Estado:", estado)