# funcion menú principal:
def menu_principal():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar empleado")
    print("2. Buscar empleado")
    print("3. Eliminar empleado")
    print("4. Calcular bonos")
    print("5. Mostrar empleados")
    print("6. Salir")
    print("=====================================")

# funcion ingresar opcion:
def ingresar_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción del menú: "))
            if (opcion >= 1) and (opcion <= 6):
                return opcion
            else:
                print("Error, debe ingresar una opción del menú.")
        except ValueError:
            print("Error, ingrese números no letras.")

# funcion validar nombre:
def validar_nombre(nombre):
    if nombre.strip() == "":
        return False
    else:
        return True
    
# funcion validar cargo:
def validar_cargo(cargo):
    if cargo.strip() == "":
        return False
    else:
        return True
    
# funcion validar salario:
def validar_salario(salario):
    if salario > 0:
        return True
    else:
        return False

# funcion 1 agregar empleado:
def agregar_empleado(coleccion):
    while True:
        nombre = input("Ingrese nombre del empleado: ")
        if validar_nombre(nombre):
            break
        else:
            print("Error, el nombre no puede estar vacío o ser sólo espacios.")
    while True:
        cargo = input("Ingrese cargo del empleado: ")
        if validar_cargo(cargo):
            break
        else:
            print("Error, el cargo no puede estar vacío o ser sólo espacios.")
    while True:
        try:
            salario = int(input("Ingrese salario del empleado: "))
            if validar_salario(salario):
                break
            else:
                print("Error, el salario debe ser un número entero mayor que cero.")
        except ValueError:
            print("Error, el salario deben ser números, no letras.")
    empleado = {
        "nombre": nombre,
        "cargo": cargo,
        "salario": salario,
        "bono": False
    }
    coleccion.append(empleado)
    print(f"Empleado {nombre} agregado con éxito.")

# funcion 2 buscar indice:
def buscar_indice(coleccion, nombre):
    for indice in range(len(coleccion)): # no olvidar len() !!!!!!!
        if coleccion[indice]["nombre"] == nombre:
            return indice
    return -1

# funcion 4 actualizar bonos:
def actualizar_bonos(coleccion):
    for empleado in coleccion:
        if empleado["salario"] <= 800000:
            empleado["bono"] = True
        else:
            empleado["bono"] = False

# programa principal:
coleccion = []
while True:
    menu_principal()
    opcion_elegida = ingresar_opcion()
    match opcion_elegida:
        case 1:
            agregar_empleado(coleccion)
        case 2:
            if len(coleccion) == 0:
                print("Error, no hay empleados registrados.")
            else: 
                nombre = input("Ingrese el nombre a buscar: ")
                posicion = buscar_indice(coleccion, nombre)
                if posicion == -1:
                    print(f"Error, nombre {nombre} no encontrado.")
                else:
                    print(f"Posición: {posicion}")
                    print(f"Nombre: {nombre}")
                    print(f"Cargo: {coleccion[posicion]['cargo']}") # comillas simples '' solo dentro de las f strings
                    print(f"Salario: ${coleccion[posicion]['salario']}")
                    print(f"Bono: {coleccion[posicion]['bono']}")
        case 3:
            nombre = input("Ingrese el nombre a eliminar: ")
            posicion = buscar_indice(coleccion, nombre)
            if posicion == -1:
                print(f"El empleado {nombre} no se encuentra registrado.")
            else:
                del(coleccion[posicion])
                print(f"Nombre {nombre} eliminado con éxito.")
        case 4:
            actualizar_bonos(coleccion)
            print("Actualización de bonos completada.")
        case 5:
            actualizar_bonos(coleccion)
            print("=== LISTA DE EMPLEADOS ===")
            for empleado in coleccion:
                if empleado["bono"]:
                    estado = "RECIBE BONO"
                else:
                    estado = "SIN BONO"
                print(f"Nombre: {empleado['nombre']}")
                print(f"Cargo: {empleado['cargo']}")
                print(f"Salario: {empleado['salario']}")
                print(f"Bono: {estado}")
                print("*******************************************")
        case 6:
            print("Gracias por usar el sistema de empleados. Hasta pronto.")
            break