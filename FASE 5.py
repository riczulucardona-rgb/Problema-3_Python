inventario = [
     ["A01", "Cuaderno profesional", 10, 15],
     ["A02", "Bolígrafo azul", 50, 30],
     ["A03", "Lápiz de grafito", 8, 20],
     ["A04", "Borrador blanco", 12, 12],
     ["A05", "Regla de 30 cm", 3, 10],
       ]

def calcular_pedido(stock_actual, stock_minimo):
   if stock_actual < stock_minimo:
    cantidad = stock_minimo - stock_actual
    return cantidad
   else:
    return 0

print("--- LISTA DE REABASTECIMIENTO ---")

for fila in inventario:
    
    nombre = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]
    
    a_pedir = calcular_pedido(stock_actual, stock_minimo)
    print("Artículo:", nombre, "- Cantidad a pedir:", a_pedir) 