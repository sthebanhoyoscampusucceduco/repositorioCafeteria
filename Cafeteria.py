__author__="Stheban Danilo Hoyos Villota"
__license__="GPL"
__version__="1.0.0"
__email__="stheban.hoyos@campusucc.edu.co"

from Menu import Menu
from Producto import Producto
from Pedido import Pedido

class Cafeteria:
    #######################################################
    #constructor
    ######################################################

    def __init__(self):
        self.__menu = Menu()
        self.__pedidos = []
        self.__productos = []

    #######################################################
    # Metodos
    ######################################################

    def regristroVenta(self, pPedido):
        self.__pedidos.append(pPedido)

    
        