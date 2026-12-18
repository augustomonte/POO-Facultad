from abc import abstractmethod, ABC
import csv

class PatenteRepetida(Exception):
    pass



class Vehiculo(ABC):
    def __init__(self, patente, horas_estimadas, tarifa):
        if patente != "":
            self.__patente = patente
        else:
            raise ValueError('La patente debe ser cargada')
        if horas_estimadas > 0:
            self.__horas_estimadas = horas_estimadas
        else:
            raise ValueError('Las horas ingresadas no son validas')
        if tarifa > 0:
            self.__tarifa = tarifa
        else:
            raise ValueError('La tarifa es invalida')

    def get_patente(self):
        return self.__patente

    def get_horas_estimadas(self):
        return self.__horas_estimadas

    def get_tarifa(self):
        return self.__tarifa

    @abstractmethod
    def calcular_tarifa(self):
        pass

    def calcular_total(self):
        if self.get_horas_estimadas() <= 8:
            return self.get_horas_estimadas() * self.calcular_tarifa()
        else:
            return (self.get_horas_estimadas() * self.calcular_tarifa()) * 1.1

class Auto(Vehiculo):
    def __init__(self, patente, horas_estimadas, tarifa):
        super().__init__(patente, horas_estimadas, tarifa)

    def calcular_tarifa(self):
        return self.get_tarifa()

    

class Moto(Vehiculo):
    def __init__(self, patente, horas_estimadas, tarifa):
        super().__init__(patente, horas_estimadas, tarifa)

    def calcular_tarifa(self):
        return self.get_tarifa() * 0.7

    
class Camioneta(Vehiculo):
    def __init__(self, patente, horas_estimadas, tarifa, adicional):
        super().__init__(patente, horas_estimadas, tarifa)
        if adicional > 0:
            self.__adicional = adicional
        else:
            raise ValueError('El adicional es invalido')

    def get_adicional(self):
        return self.__adicional

    def calcular_tarifa(self):
        return self.get_tarifa() + self.get_adicional()

def guardado_vehiculos(vehiculos):

    with open("vehiculos.csv", 'w', encoding='utf-8') as archivo:
        for vehiculo in vehiculos:
            if isinstance(vehiculo, Auto):
                tipo = "AUTO"
                linea = f'{tipo};{vehiculo.get_patente()};{vehiculo.get_horas_estimadas()};{vehiculo.get_tarifa()}\n'
                archivo.write(linea)
            elif isinstance(vehiculo, Moto):
                tipo = "MOTO"
                linea = f'{tipo};{vehiculo.get_patente()};{vehiculo.get_horas_estimadas()};{vehiculo.get_tarifa()}\n'
                archivo.write(linea)
            elif isinstance(vehiculo, Camioneta):
                tipo = "CAMIONETA"
                linea = f'{tipo};{vehiculo.get_patente()};{vehiculo.get_horas_estimadas()};{vehiculo.get_tarifa()};{vehiculo.get_adicional()}\n'
                archivo.write(linea)
            else:
                raise TypeError('El tipo no fue reconocido')

def recuperar_vehiculos():

    vehiculos2 = []

    with open('vehiculos.csv', 'r', encoding='utf-8') as archivo:
        for linea in archivo:
            datos = linea.split(';')
            if datos[0] == "AUTO":
                patente = datos[1]
                horas = int(datos[2])
                base = float(datos[3])
                o = Auto(patente,horas,base)
                vehiculos2.append(o)
            elif datos[0] == "MOTO":
                patente = datos[1]
                horas = int(datos[2])
                base = float(datos[3])
                o = Moto(patente,horas,base)
                vehiculos2.append(o)
            elif datos[0] == "CAMIONETA":
                patente = datos[1]
                horas = int(datos[2])
                base = float(datos[3])
                adicional = float(datos[4])
                o = Camioneta(patente,horas,base,adicional)
                vehiculos2.append(o)

        return vehiculos2