nombre_ciudad = str(input("Ingrese el nombre de la ciudad:"))
temperatura_celsius = float(input("Ingrese la temperatura actual de la ciudad en grados celsius:"))
cantidad_estaciones = int(input("Ingrese la cantidad de estaciones disponibles:"))
medicion_automatica = bool(input("¿La medicion fue automatica?"))

farenheit = (temperatura_celsius * 9 / 5) + 32
kelvin = temperatura_celsius + 273.15

print("El nombre de la ciudad es:" + str(nombre_ciudad))
print(f"La temperatura en celsius es:{temperatura_celsius}")
print(f"La temperatura en farenheir es:{farenheit}")
print(f"La temperaura en kelvin es: {kelvin}")
print(f"La cantidad de estaciones disponibles son: {cantidad_estaciones}")
print("¿Medicion automatica?" + str(medicion_automatica))
