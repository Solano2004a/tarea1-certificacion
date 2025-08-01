def identificador(ladoA, ladoB, LadoC):
  if ladoA == ladoB and ladoB == LadoC:
    return "Equilátero"
  elif ladoA == ladoB or ladoB == LadoC or ladoA == LadoC:
    return "Isósceles"
  else:
    return "Escaleno"
def main():
  ladoA = float(input("Ingrese el lado A: "))
  ladoB = float(input("Ingrese el lado B: "))
  LadoC = float(input("Ingrese el lado C: "))
  
  tipo_triangulo = identificador(ladoA, ladoB, LadoC)
  print(f"El triángulo es: {tipo_triangulo}")
if __name__ == "__main__":
  main()
