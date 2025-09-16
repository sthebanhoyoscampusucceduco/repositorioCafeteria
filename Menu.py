__author__="Stheban Danilo Hoyos Villota"
__license__="GPL"
__verion__="1.0.0"
__email__="stheban.hoyos@campusucc.edu.co"

from Producto import Producto 

class Menu:
    ######################
    # Constructor
    ######################

    def __init__(self):
        self.__productos = []
    
    #############################################
    # Metodos
    ############################################

    __method__= "agregarProducto"
    __params__= "pProducto"
    __returns__= "ninguno"
    __description__= "metodo que permite agregar un producto al menu" 
    def agregarProducto(self, pProducto):
        #aqui va mi codigo
        self.__productos.append(pProducto)

    __method__= "eliminarProducto"
    __params__= "pProducto"
    __returns__= "ninguno"
    __description__= "metodo que permite eliminar un producto del menu" 
    def eliminarProducto(self, pProducto):
        #aqui va mi codigo
        if pProducto in self.__productos:
            self.__productos.remove(pProducto)
        else:
            print("El producto no se encuentra en el menu")

    __method__= "buscarProducto"
    __params__= "pNombre"
    __returns__= "producto"
    __description__= "metodo que permite buscar un producto en el menu" 
    def buscarProducto(self, pNombre):
        #aqui va mi codigo
        for producto in self.__productos:
            if producto.darNombre() == pNombre:
                return producto
        return None