__author__="Stheban Danilo Hoyos Villota"
__license__="GPL"
__verion__="1.0.0"
__email__="stheban.hoyos@campusucc.edu.co"

class Producto:

    ######################
    # Constructor
    ######################

    def __init__(self, pNombre, pPrecio):
        self.__nombre = pNombre
        self.__precio = pPrecio

    ##################################################
    # Metodos
    ##################################################

    __method__= "darNombre"
    __params__= "ninguno"
    __returns__= "nombre"
    __description__= "metodo que permite dar el nombre del producto" 
    def darNombre(self):
        #aqui va mi codigo
        return self.__nombre
    
    __method__= "darPrecio"
    __params__= "ninguno"
    __returns__= "precio"
    __description__= "metodo que permite dar el precio del producto" 
    def darPrecio(self):
        #aqui va mi codigo
        return self.__precio