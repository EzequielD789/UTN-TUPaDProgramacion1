# Ejercicio 1— “Caja del Kiosco”

nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
    print("Error, escribe tu nombre solo con letras sin espacios.")
    nombre = input("Ingrese su nombre: ")

cantidad_productos = input("Ingrese la cantidad de productos que llevara: ")
while not cantidad_productos.isdigit() or int(cantidad_productos) == 0:
    print("Error, ingrese solo numeros enteros y que su valor no sea cero.")
    cantidad_productos = input("Ingrese la cantidad de productos que llevara: ")

cantidad_productos = int(cantidad_productos)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad_productos + 1):
    precio = input(f"Ingrese el valor del Producto {i}: ")
    while not precio.isdigit() or int(precio) == 0:
        print("Error, ingrese solo numeros enteros o un valor que no sea cero")
        precio = input(f"Producto {i} - Precio: ")

    precio = int(precio)
    total_sin_descuento += precio

    descuento = input("¿Tiene descuento? (S/N): ").lower()

    while descuento != "s" and descuento != "n":
        print("Error: ingrese S o N")
        descuento = input("¿Tiene descuento? (S/N): ").lower()
    if descuento == "s":
        precio_con_desc = precio * 0.9
    else:
        precio_con_desc = precio

    total_con_descuento += precio_con_desc

promedio = total_con_descuento / cantidad_productos

print(f"Total sin descuentos ${total_sin_descuento}")
print(f"Total con descuentos ${total_con_descuento}")
print(f"Ahorro total ${total_sin_descuento - total_con_descuento}")
print(f"Promedio por producto ${promedio:.2f}")
