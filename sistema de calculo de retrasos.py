print("sistema de cálculo de retrasos")
opcion = 0
while opcion != 2:
    print("menú:")
    print("1. ingresar tarea y calcular retraso")
    print("2. salir")
    opcion = int(input("Elija una opción: "))
    if opcion == 1:
        print("ingrese los datos de la tarea:")
        dias_asignados = int(input("Días asignados:"))
        dias_usados = int(input("Días usados:"))
        dias_de_retraso = dias_usados - dias_asignados
        if dias_de_retraso > 0:
            porcentaje_de_retraso = (dias_de_retraso / dias_asignados) * 100
        else:
            dias_de_retraso = 0
            porcentaje_de_retraso = 0
        print( "Resultado de la tarea")
        print("Días asignados:",dias_asignados)
        print("Días usados:",dias_usados)
        print("Retraso  en días:",dias_de_retraso)
        print("Porcentaje de retraso:",porcentaje_de_retraso,"%")
    elif opcion == 2:
        print("Saliendo de el programa")
    else:
     print("Opción no válida. Intente de nuevo.")









    