from abc import ABC, abstractmethod
import csv
import os

# # # #  DECORADOR  # # # #

def cargando_operacion(f):

    def fi(*args, **kwargs):
        print("Iniciando Operacion:", f.__name__)
        res = f(*args, **kwargs)
        print("Finalizo la operacion", f.__name__)
        return res
    return fi

# # # #  CLASES  # # # #  

class Material(ABC):
    def __init__(self, codigo, titulo, dias_prestamo):
            if codigo <= 0:
                raise ValueError('El codigo ingresado es invalido')
            else:
                self.__codigo = codigo
            if titulo == "":
                raise ValueError('El titulo ingresado es invalido')
            else:
                self.__titulo = titulo
            if dias_prestamo <= 0:
                raise ValueError('Los dias ingresados son invalidos')
            else:
                self.__dias_prestamo = dias_prestamo

    def get_codigo(self):
        return self.__codigo

    def get_titulo(self):
        return self.__titulo

    def get_dias_prestamo(self):
        return self.__dias_prestamo

    @abstractmethod
    def calcular_costo(self):
        pass

    def mostrar_informacion(self):
        print(f'Codigo: {self.get_codigo()}')
        print(f'Titulo: {self.get_titulo()}')
        print(f'Dias Prestamo: {self.get_dias_prestamo()}')


class Libro(Material):
    def __init__(self, codigo, titulo, dias_prestamo, valor_dia):
        super().__init__(codigo, titulo, dias_prestamo)
        if valor_dia <= 0:
            raise ValueError('El valor diario no es valido')
        else:
             self.__valor_dia = valor_dia

    def get_valor_diario(self):
        return self.__valor_dia

    def calcular_costo(self):
        return self.get_dias_prestamo() * self.get_valor_diario()

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print('Tipo: LIBRO')
        print(f'Costo del prestamo: {self.calcular_costo()}')
        print(f'Valor diario: {self.get_valor_diario()}')

class Revista(Material):
    def __init__(self, codigo, titulo, dias_prestamo, costo_fijo):
        super().__init__(codigo, titulo, dias_prestamo)
        if costo_fijo <= 0:
            raise ValueError('El costo fijo debe ser mayor a 0')
        else:
            self.__costo_fijo = costo_fijo

    def get_costo_fijo(self):
        return self.__costo_fijo

    def calcular_costo(self):
        return self.get_costo_fijo()

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print('Tipo: REVISTA')
        print(f'Costo fijo: {self.get_costo_fijo()}')
        print(f'Costo del prestamo: {self.get_costo_fijo()}')


# # # #  GUARDAR EN ARCHIVO  # # # #
@cargando_operacion
def guardar_materiales(materiales):

    with open("materiales.csv", "w", encoding="utf-8") as archivo:
        for material in materiales:
            if isinstance(material, Libro):
                tipo = "LIBRO"
                adicional = material.get_valor_diario()
            if isinstance(material, Revista):
                tipo = "REVISTA"
                adicional = material.get_costo_fijo()

            linea = f'{tipo};{material.get_codigo()};{material.get_titulo()};{material.get_dias_prestamo()};{adicional}\n'

            archivo.write(linea)

# # # #  RECUPERAR ARCHIVO  # # # #
@cargando_operacion
def recuperar_materiales():

    materiales2 = []

    with open("materiales.csv", "r", encoding='utf-8') as archivo:
        for linea in archivo:
            datos = linea.split(";")

            tipo = datos[0]
            codigo = int(datos[1])
            titulo = datos[2]
            dias = int(datos[3])
            adicional = float(datos[4])

            if tipo == "LIBRO":
                mat = Libro(codigo, titulo, dias, adicional)
            elif tipo == "REVISTA":
                mat = Revista(codigo, titulo, dias, adicional)
            else:
                raise ValueError('Tipo de Material desconocido')

            materiales2.append(mat)

    return materiales2


def main():
    materiales = []

    try:
        obj1 = Libro(1, "Elon Musk", 3, 100)
        obj2 = Revista(2, "Caras", 5, 1500)
        obj3 = Libro(3, "Anita", 4, 300)
        obj4 = Revista(4, "Clarin", 6, 2000)
        obj5 = Libro(5, "Batman", 3, 500)
        materiales.append(obj1)
        materiales.append(obj2)
        materiales.append(obj3)
        materiales.append(obj4)
        materiales.append(obj5)
    except ValueError as e:
        ValueError('Error en la carga de Materiales', e)

    for material in materiales:
        material.mostrar_informacion()
        print('------------')

    guardar_materiales(materiales)

    recuperar_materiales()

main()