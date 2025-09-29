from enum import Enum

class tipoCom(Enum):
    Gasolina = 1
    Bioetanol = 2
    Diesel = 3
    Biodisesel = 4
    Gas_natural = 5

class tipoA(Enum):
    Ciudad = 1
    Subcompacto = 2
    Compacto = 3
    Familiar = 4
    Ejecutivo = 5
    Suv = 6

class tipoColor(Enum):
    Blanco = 1
    Negro = 2
    Rojo = 3
    Naranja = 4
    Amarillo = 5
    Verde = 6
    Azul = 7
    Violeta = 8

class Automovil:
  def __init__(self, marca, modelo, motor, tipoCombustible, tipoAutomovil, numeroPuertas, cantidadAsientos, velocidadMaxima, color ):
        self.marca = marca
        self.modelo = modelo
        self.motor = motor
        self.tipoCombustible = tipoCombustible
        self.tipoAutomovil = tipoAutomovil
        self.numeroPuertas = numeroPuertas
        self.cantidadAsientos = cantidadAsientos
        self.velocidadMaxima = velocidadMaxima
        self.color = color
        self.velociadadActual = 0

  def setVelocidadActual(self, velocidadActual):
        self.velocidadActual = velocidadActual
        return velocidadActual

  def acelerar(self, incrementoVelocidad):
        if self.velocidadActual + incrementoVelocidad < self.velocidadMaxima:
              self.velocidadActual = self.velocidadActual + incrementoVelocidad
        else:
              print("No se puede incrementar a una velocidad superior a la máxima del automovil")

  def desacelerar(self, decrementoVelocidad):
        if self.velocidadActual - decrementoVelocidad > 0:
              self.velocidadActual = self.velocidadActual - decrementoVelocidad
        else:
              print("No se puede decrementar a una velocidad negativa")

  def frenar(self):
    self.velocidadActual = 0

  def calcularTiempoLlegada(self, distancia):
        return distancia/self.velociadadActual

  def imprimir(self):
        print("Marca =", self.marca)
        print("Modelo =", self.modelo)
        print("Motor =", self.motor)
        print("Tipo de combustible =", self.tipoCombustible.name)
        print("Tipo de automóvil =", self.tipoAutomovil.name)
        print("Número de puertas =", self.numeroPuertas)
        print("Cantidad de asientos =", self.cantidadAsientos)
        print("Velocidad máxima =", self.velocidadMaxima)
        print("Color =", self.color.name)

if __name__ == "__main__":
    auto1 = Automovil("Ford", 2018, 3, tipoCom.Diesel, tipoA.Ejecutivo, 5, 6, 250, tipoColor.Negro)

    auto1.imprimir()

    auto1.setVelocidadActual(100)
    print("Velocidad actual =", auto1.velocidadActual)
    auto1.acelerar(20)
    print("Velocidad actual =", auto1.velocidadActual)
    auto1.desacelerar(50)
    print("Velocidad actual =", auto1.velocidadActual)
    auto1.frenar()
    print("Velocidad actual =", auto1.velocidadActual)
    auto1.desacelerar(20)
