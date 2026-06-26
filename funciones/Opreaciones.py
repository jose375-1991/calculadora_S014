memoria = []

def suma(n):

    for i in range(n):
        nro=int(input("ingrese nro.", i+1))
        total+=nro

    return total


def suma(n1, n2):
    return

def resta(n1, n2):
    return      

def dividir(n1, n2):
    return      

def multiplicar(n1,n2):
    return

while True:

    print("---CALCULADORA---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Dividir")
    print("4. Multiplicar")
    print("5. Salir")

    op=input("Digite la opcion del menu: ")

    match op:
        case '1':
            res=suma(int(input("ingrese cantidad de nros. a sumar:")))
            memoria.append(res)



            
        case '2':
            print(int(input("ingrese cantidad de nros. a Restar:")))

        case '3':  
            print(int(input("ingrese cantidad de nros. a Dividir:")))

        case '4':
            print(int(input("ingrese cantidad de nros. a Multiplicar:")))

        case '5':
            print("Usted a salido del sistema!!!")
            break

        case _:
            print("opcion no valida")                 

