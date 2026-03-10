from clases.herencia2.gato import Gato
from clases.herencia2.perro import Perro
from clases.herencia2.pez import Pez
def menu():
    ga = Gato("Felino", "Gordo", 1000)
    pe = Perro("Canino", "Flaco", 3000)
    pes = Pez("Vertebrado Acuático", "Ajalandra", 5)
    
    while True:
        print(":: Menú ::")
        print("1. Gato")
        print("2. Perro")
        print("3. Pez")
        print("4. Salir")
        OP = int(input("Ingrese la opción: "))
        match(OP):
            case 1:
                print(ga)
                ga.respirar()
                ga.Maullar()
                print()
            case 2:
                print(pe)
                pe.respirar()
                pe.Ladrar()
                print()
            case 3:
                print(pes)
                pes.respirar()
                pes.Nadar()
                print()
            case 4:
                print("Hasta pronto... ")
                break
            case _:
                print("Valor Invalido, vuelva a ingresar")               
                print()
    