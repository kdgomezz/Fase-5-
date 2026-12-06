#Kelly Daniela Gomez Zambrano - CC 1110600756
#Grupo 213022_291
#Fundamentos de programación
#Código fuente: autoría propia

menu = [
    ["Hamburguesa", "Comida_rapida", 22000],
    ["Pizza", "Comida_rapida", 28000],
    ["Perro caliente", "Comida_rapida", 15000],
    ["Ensalada", "Ensaladas", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Brownie", "Postres", 12000]
]

categoria_objetivo = "Comida_rapida"
umbral = 20000
descuento = 0.15

def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final

print("=== MENÚ DEL RESTAURANTE ===")
print("Promoción: 15% de descuento en comida rápida superior a $20.000")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"\nProducto: {nombre}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final al aplicar promoción (si aplica): ${precio_final:,.0f}")

print("\n=== FIN DEL MENÚ ===")