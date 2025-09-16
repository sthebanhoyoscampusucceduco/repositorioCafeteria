__author__="Stheban Danilo Hoyos Villota"
__license__="GPL"
__verion__="1.0.0"
__email__="stheban.hoyos@campusucc.edu.co"

from Producto import Producto
from Menu import Menu

class Pedido:
    ######################
    # Constructor
    ######################

    def __init__(self, pMenu):
        self.__menu = pMenu
        self.__productos_pedidos = []
    
    #############################################
    # Metodos
    ############################################

    __method__= "agregarProducto"
    __params__= "pNombreProducto"
    __returns__= "ninguno"
    __description__= "metodo que permite agregar un producto al pedido" 
    def agregarProducto(self, pNombreProducto):
        #aqui va mi codigo
        producto = self.__menu.buscarProducto(pNombreProducto)
        if producto is not None:
            self.__productos_pedidos.append(producto)
        else:
            print("El producto no se encuentra en el menu")

    __method__= "calcularTotal"
    __params__= "ninguno"
    __returns__= "total"
    __description__= "metodo que permite calcular el total del pedido" 
    def calcularTotal(self):
        #aqui va mi codigo
        total = 0
        for producto in self.__productos_pedidos:
            total += producto.darPrecio()
        return total
    
    __method__= "descuentoEstudianteCarnet"
    __params__= "porcentaje"
    __returns__= "total con descuento"
    __description__= "metodo que permite aplicar un descuento al total del pedido si el cliente es estudiante y presenta su carnet"
    def descuentoEstudianteCarnet(self, porcentaje):
        total = self.calcularTotal()
        descuento = total * (porcentaje / 100)
        return total - descuento
    
    __method__= "mostrarProductosPedidos"
    __params__= "ninguno"
    __returns__= "ninguno"
    __description__= "metodo que permite mostrar los productos pedidos"
    def mostrarProductosPedidos(self):
        for producto in self.__productos_pedidos:
            print(f"Producto: {producto.darNombre()}, Precio: {producto.darPrecio()}")