class Espada:
    def atacar(self):
        return "Tienes una espada"

class Barco:
    def mover(self):
        return "Estas en un barco"

class Revolver:
    def atacar(self):
        return "Tienes un arma"

class Caballo:
    def mover(self):
        return "Montando el caballo"

#fabricas
class FabricaPirata:
    def crear_arma(self):
        return Espada()
    
    def crear_transporte(self):
        return Barco()

class FabricaVaquero:
    def crear_arma(self):
        return Revolver()
    
    def crear_transporte(self):
        return Caballo()

##clientes 
def ejecutar_juego(fabrica):
    arma = fabrica.crear_arma()
    transporte = fabrica.crear_transporte()
    
    print(arma.atacar())
    print(transporte.mover())

# ejecucion

print("--- Opcion Piratas ---")
fabrica = FabricaPirata()
ejecutar_juego(fabrica)

print("\n--- Opcion Vaqueros ---")
fabrica = FabricaVaquero()
ejecutar_juego(fabrica)