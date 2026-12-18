from abc import ABC, abstractmethod
import csv

class SueldoExcedido(Exception):
    pass

def cargando_operacion(f):

    def fi(*args, **kwargs):
        print('Iniciando operacion', f.__name__)
        res = f(*args, **kwargs)
        print('Finalizo la operacion', f.__name__)
        return res
    return fi


class Empleado(ABC):
    def __init__(self, legajo, nombre, antiguedad):
        if legajo > 0:
            self.__legajo = legajo
        else:
            raise ValueError('El legajo es invalido')
        if nombre != '':
            self.__nombre = nombre
        else:
            raise ValueError('El nombre es invalido')
        if antiguedad >= 0:
            self.__antiguedad = antiguedad
        else:
            raise ValueError('La antiguedad es invalida')

    def get_legajo(self):
        return self.__legajo

    def get_nombre(self):
        return self.__nombre

    def get_antiguedad(self):
        return self.__antiguedad

    @abstractmethod
    def calcular_sueldo(self):
        pass

    def mostrar_informacion(self):
        print(f'Legajo: {self.get_legajo()}')
        print(f'Nombre: {self.get_nombre()}')
        print(f'Antiguedad: {self.get_antiguedad()}')

class EmpleadoMensual(Empleado):
    def __init__(self, legajo, nombre, antiguedad, sueldo_base):
        super().__init__(legajo, nombre, antiguedad)
        if sueldo_base > 0:
            self.__sueldo_base = sueldo_base
        else:
            raise ValueError('El sueldo es invalido')

    def get_sueldo_base(self):
        return self.__sueldo_base

    def calcular_sueldo(self):
        return self.get_sueldo_base() + ((self.get_sueldo_base() * 0.02) * self.get_antiguedad())

    def mostrar_informacion(self):
        print(f'EMPLEADO MENSUAL')
        super().mostrar_informacion()
        print(f'Sueldo Base: {self.get_sueldo_base()}')
        print(f'Sueldo Final: {self.calcular_sueldo()}')
        print('********************')

class EmpleadoPorHora(Empleado):
    def __init__(self, legajo, nombre, antiguedad, horas_trabajadas, valor_hora):
        super().__init__(legajo, nombre, antiguedad)
        if horas_trabajadas >= 0:
            self.__horas_trabajadas = horas_trabajadas
        else:
            raise ValueError('Las horas son invalidas')
        if valor_hora > 0:
            self.__valor_hora = valor_hora
        else:
            raise ValueError('El monto a pagar por hora es invalido')

    def get_horas_trabajadas(self):
        return self.__horas_trabajadas

    def get_valor_hora(self):
        return self.__valor_hora

    def calcular_sueldo(self):
        return self.get_horas_trabajadas() * self.get_valor_hora()

    def mostrar_informacion(self):
        print(f'EMPLEADO POR HORA')
        super().mostrar_informacion()
        print(f'Horas Trabajadas: {self.get_horas_trabajadas()}')
        print(f'Valor por hora: {self.get_valor_hora()}')
        print(f'Sueldo Final: {self.calcular_sueldo()}')
        print('********************')

@cargando_operacion
def guardar_empleados(empleados):

    with open("empleados.csv", 'w', encoding='utf-8') as archivo:

        for empleado in empleados:
            if isinstance(empleado, EmpleadoMensual):
                tipo = "MENSUAL"
                linea = f"{tipo};{empleado.get_legajo()};{empleado.get_nombre()};{empleado.get_antiguedad()};{empleado.get_sueldo_base()}\n"
                archivo.write(linea)
            elif isinstance(empleado, EmpleadoPorHora):
                tipo = "POR_HORA"
                linea = f"{tipo};{empleado.get_legajo()};{empleado.get_nombre()};{empleado.get_antiguedad()};{empleado.get_horas_trabajadas()};{empleado.get_valor_hora()}\n"
                archivo.write(linea)
            else:
                raise TypeError('No se pudo cargar el archivo correctamente')

@cargando_operacion
def recuperar_empleados():

    empleados2 = []

    try:
        with open("empleados.csv", "r", encoding='utf-8') as archivo:
             
             for linea in archivo:
                try:
                    datos = linea.split(';')
                    if datos[0] == "MENSUAL":
                        legajo = int(datos[1])
                        nombre = datos[2]
                        antiguedad = float(datos[3])
                        sueldo = float(datos[4])
                        o = EmpleadoMensual(legajo, nombre, antiguedad, sueldo)
                        empleados2.append(o)

                    elif datos[0] == "POR_HORA":
                        legajo = int(datos[1])
                        nombre = datos[2]
                        antiguedad = float(datos[3])
                        horastrabajadas = float(datos[4])
                        valorhora = float(datos[5])
                        o = EmpleadoPorHora(legajo, nombre, antiguedad, horastrabajadas, valorhora)
                        empleados2.append(o)
                    else:
                        raise TypeError('Tipo de empleado invalido')
                except ValueError as e:
                    print('Datos invalido', e)
                except TypeError as e:
                    print('Tipo desconocido', e)
                except IndexError:
                    print('Dato no reconocido')
                    

    except FileNotFoundError:
            print('No fue encontrado el archivo')

    return empleados2

def validar_sueldo(empleado, tope):
    if empleado.calcular_sueldo() <= tope:
        print("Sueldo Validado")
    else:
        raise SueldoExcedido(f'El sueldo del empleado: {empleado.get_legajo()}-{empleado.get_nombre()} supera el permitido')



def main():

    empleados = []

    emp1 = EmpleadoMensual(1, "Roberto Gimenez",2 ,100000)
    emp2 = EmpleadoPorHora(2, "Augusto Montenegro", 1, 8, 200)
    emp3 = EmpleadoMensual(3, "Antonio Liberti", 3, 100000)
    emp4 = EmpleadoPorHora(4, "Natalia Rodriguez", 2, 6, 500)

    empleados.append(emp1)
    empleados.append(emp2)
    empleados.append(emp3)
    empleados.append(emp4)

    # guardar_empleados(empleados)

    nueva = recuperar_empleados()

    for empleado in nueva:
        empleado.mostrar_informacion()


main()