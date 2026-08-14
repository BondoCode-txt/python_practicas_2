nombre_huesped = str(input("Ingrese su nombre:"))
cantidad_noches = int(input("Ingrese la cantidad de noches que estuvo:"))
valor_noche = float(input("Ingrese el valor de cada noche en el hotel:"))
cantidad_huespedes = int(input("Ingrese cuantas personas se hospedaran:"))
requiere_parqueadero =bool(input("¿Requiere parqueader?"))

valor_estadia = cantidad_noches * valor_noche
tasa_servicio = valor_estadia * 0.08
total_pagar = valor_estadia + tasa_servicio

print("El nombre del huesped es:" + str(nombre_huesped))
print(f"La cantidad de noches que estara son:{cantidad_noches}")
print(f"El valor de la noche es:{valor_noche}")
print(f"Los huespedes que se hospedaran son:{cantidad_huespedes}")
print("¿Requiere parqueader?" + str(requiere_parqueadero))
print(f"El total a pagar por su estadia es:{total_pagar}")
