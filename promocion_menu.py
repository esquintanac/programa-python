# Constantes de la promocion
PORCENTAJE_DESCUENTO = 0.15
FACTOR_PRECIO_FINAL = 1 - PORCENTAJE_DESCUENTO

# Variables de configuracion de la promocion
categoria_objetivo = "Platos Fuertes"
umbral_precio = 25000.0

# Matriz del menu: [Nombre del producto, Categoria, Precio base]
menu = [
    ["Bandeja Paisa", "Platos Fuertes", 34000.0],
    ["Ajiaco Santafereño", "Platos Fuertes", 28000.0],
    ["Sopa de Lentejas", "Entradas", 14000.0],
    ["Empanada de Carne", "Entradas", 12000.0],
    ["Jugo Natural de Mango", "Bebidas", 8500.0],
    ["Limonada de Coco", "Bebidas", 8500.0],
    ["Tiramisú", "Postres", 16000.0],
]

def calcular_precio_final(precio_base, categoria, categoria_promo, precio_minimo):
    """Calcula el precio final aplicando el 15% si cumple categoria y umbral."""
    if categoria == categoria_promo and precio_base > precio_minimo:
        precio_final = precio_base * FACTOR_PRECIO_FINAL
    else:
        precio_final = precio_base

    return round(precio_final, 2)

def mostrar_menu_con_promocion(matriz_menu, categoria_promo, precio_minimo):
    """Recorre el menu y muestra precio base y precio final de cada producto."""
    print(f"Promoción activa: 15% en '{categoria_promo}' con precio base > {precio_minimo}\n")
    print(f"{'Producto':<25} {'Precio base':>14} {'Precio final':>14} {'Estado'}")
    print("-" * 70)

    for producto in matriz_menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_promo, precio_minimo
        )
        aplico_promo = "15% desc." if precio_final < precio_base else "Sin promo"

        print(f"{nombre:<25} {precio_base:>14.2f} {precio_final:>14.2f} {aplico_promo}")

if __name__ == "__main__":
    mostrar_menu_con_promocion(menu, categoria_objetivo, umbral_precio)