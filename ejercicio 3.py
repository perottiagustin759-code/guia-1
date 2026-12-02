cantidad = int(input("¿Cuántas notas vas a cargar? "))
contador = 0
suma = 0
for i in range(cantidad):
    nota = float(input("Ingrese la nota:"))
    suma = suma + nota
    contador = contador + 1

promedio = suma / cantidad
if promedio > 9:
   print("Alumno Destacado")
