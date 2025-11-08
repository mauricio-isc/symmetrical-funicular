#TODO: factory method es un patron de diseño creacional que proporciona una interfaz para crear objetos en una superclase, mientras permite a las subclases alterar el tipo de objetos
#que se crearas

#TODO: Ejercicio: Sistema de transporte 
#Contexto: Estás desarrollando un sistema de logistica que necesita manejar diferentes tipos de transporte, El sistema debe ser extensible para agregar nuevos tipos de transporte
#en el futuro.
#RequisitoS:
#Crea una jerarquia de productos para diferentes medios de transporte
#Implementa un factory method para crear estos transportes
#El sistema debe poder caluclar el costo de envio y tiempo estimado

from abc import ABC, abstractmethod

#! Definir la interfaz del producto: (transporte)
class Transporte(ABC):
    @abstractmethod
    def calcular_costo(self, distancia: float) :
        pass


