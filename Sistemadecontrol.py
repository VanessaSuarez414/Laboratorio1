# Sistema de acceso seguro a un edificio

# Entradas
nivel_usuario = int(input("Ingrese su nivel de acceso (0 a 5): "))
tarjeta_activa = input("¿Su tarjeta está activa? (si/no): ")
dias_contrasena = int(input("Hace cuántos días cambió su contraseña: "))

# Nivel requerido
nivel_requerido = 3

# Verificación de condiciones
if nivel_usuario < nivel_requerido:
    print("Acceso denegado: nivel de acceso insuficiente.")
elif tarjeta_activa == "no":
    print("Acceso denegado: la tarjeta no está activa.")
elif dias_contrasena > 30:
    print("Acceso denegado: debe actualizar su contraseña.")
else:
    print("Acceso permitido: Bienvenido al área restringida.")
