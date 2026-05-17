# Fundamentos de Programación - Evaluación Final POA
# Problema 5 - Registro semanal de horas trabajadas

def calcular_jornada(horas_semana):
    total = sum(horas_semana)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


empleados = {
    1: "Milena Ortiz",
    2: "Camila Pachón",
    3: "Samuel Torres",
    4: "Miguel Rojas"
}

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

registro = {}
empleados_registrados = 0

while empleados_registrados < 4:
    print("\n===== SELECCIÓN DE EMPLEADO =====\n")

    for clave, nombre in empleados.items():
        print(f"{clave}. {nombre}")

    print()
    opcion = int(input("Seleccione el empleado: "))

    if opcion not in empleados:
        print("\nEmpleado no válido.")
        continue

    if opcion in registro:
        print("\nEse empleado ya fue registrado.")
        continue

    nombre_empleado = empleados[opcion]
    horas_semana = []

    print(f"\n===== REGISTRO DE {nombre_empleado.upper()} =====")

    for dia in dias:
        while True:
            print(f"\n----- {dia.upper()} -----")

            entrada = int(input("Hora de entrada (horario militar): "))
            salida = int(input("Hora de salida (horario militar): "))

            if salida > entrada:
                horas_trabajadas = salida - entrada
                horas_semana.append(horas_trabajadas)
                break
            else:
                print("\nError: La hora de salida debe ser mayor que la hora de entrada.")

    registro[opcion] = [nombre_empleado] + horas_semana
    empleados_registrados += 1

    print("\nRegistro completado correctamente.")

print("\n===== REPORTE FINAL =====")

for datos in registro.values():
    nombre = datos[0]
    horas = datos[1:]

    total, clasificacion = calcular_jornada(horas)

    print(f"\nEmpleado: {nombre}")
    print(f"Horas trabajadas por día: {horas}")
    print(f"Total semanal: {total}")
    print(f"Clasificación: {clasificacion}")
    print()
    print()