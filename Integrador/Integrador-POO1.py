from abc import ABC, abstractmethod
import csv
import os


#### - - - - CLASES - - - - ####

class Material():
    def __init__(self, codigo, titulo, dias_prestamo):

            if codigo <= 0:
                raise ValueError('El codigo debe ser positivo')
            if titulo == '':
                raise ValueError('No puede ingresar un titulo vacio')
            if dias_prestamo <= 0:
                raise ValueError('Ingrese dias de prestamo mayores a 0')
            
            self.__codigo = codigo
            self.__titulo = titulo
            self.__dias_prestamo = dias_prestamo

    @property
    def codigo(self):
        return self.__codigo

    @property
    def titulo(self):
        return self.__titulo

    @property
    def dias_prestamo(self):
        return self.__dias_prestamo

    @abstractmethod
    def calcular_costo(self):
        pass    

    def mostrar_informacion(self):
        print('************')
        print('Codigo:', self.codigo)
        print('Titulo:', self.titulo)
        print('Dias de Prestamo:', self.dias_prestamo)

        

class Libro(Material):
    def __init__(self, codigo, titulo, dias_prestamo, valor_dia):
        super().__init__(codigo, titulo, dias_prestamo)
        if valor_dia <= 0:
            raise ValueError('El valor diario debe ser mayor a 0')
        self.__valor_dia = valor_dia

    @property
    def valor_dia(self):
        return self.__valor_dia
    
    def calcular_costo(self):
        return self.dias_prestamo * self.valor_dia

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print('Valor del dia:', self.valor_dia)
        print('Costo del prestamo:', self.calcular_costo())


class Revista(Material):
    def __init__(self, codigo, titulo, dias_prestamo, costo_fijo):
        super().__init__(codigo, titulo, dias_prestamo)
        if costo_fijo <= 0:
            raise ValueError('El costo dijo debe ser mayor a 0')
        self.__costo_fijo = costo_fijo

    @property
    def costo_fijo(self):
        return self.__costo_fijo

    def calcular_costo(self):
        return self.costo_fijo

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print('Costo del prestamo:', self.calcular_costo())

#### - - - - DECORADOR - - - - ####

def registrar_operacion(f):

    def funcion_interna(*arg, **kwargs):
        print('Iniciando Operacion', f.__name__)
        res = f(*arg, **kwargs)
        print('Finalizo la Operacion', f.__name__)
        return res
    return funcion_interna


#### - - - - GUARDAR EN ARCHIVO - - - - ####

def guardar_materiales(materiales):

    with open("materiales.csv", "w", encoding="utf-8") as archivo:
        for material in materiales:
            ## QUE TIPO ES?
            if isinstance(material, Libro):
                tipo = "LIBRO"
                adicional = material.valor_dia

            if isinstance(material, Revista):
                tipo = "REVISTA"
                adicional = material.costo_fijo

            linea = f'{tipo};{material.codigo};{material.titulo};{material.dias_prestamo};{adicional}\n'

            archivo.write(linea)


#### - - - - RECUPERAR ARCHIVO - - - - ####

def recuperar_materiales():
    materiales = []
    with open("materiales.csv", 'r', encoding='utf-8') as archivo:
        for linea in archivo:
            datos = linea.split(';')
            tipo, codigo, titulo, dias, adicional = datos()

            if tipo == "LIBRO":
                mat = Libro(codigo, titulo, dias, adicional)

            elif tipo == "REVISTA":
                mat = Revista(codigo, titulo, dias, adicional)

            else:
                raise ValueError('Material Desconocido')

        materiales.append(mat)

    return materiales


#### - - - - PROGRAMA PRINCIPAL - - - - ####

## CREAMOS MATERIALES ##

materiales = []

m1 = Libro(1, "Principito", 5, 1000)
m2 = Libro(2, "Elon Musk Biography", 7, 1000)
m3 = Revista(3, "Clarin", 4, 500)
m4 = Revista(4, "Gente", 4, 250)

materiales.append(m1)
materiales.append(m2)   
materiales.append(m3)   
materiales.append(m4)

print("Materiales Registrados:")
for m in materiales:
    m.mostrar_informacion()