
def par_impar()
# pide numeros al usuario hasta que intruduzca 0, e indica si son par o impar
return
# un mensaje indicando que el programa finalizo
num=1
while num 1=0:
    print ("digite un numero:")
    num= int(input())
    if num !=0:
        # se agrega esta condicion para que no diga que 0 es para
        if num % 2 == 0:
            print("el numero es par")
            else:
                print("el numero es impar")
                return("finalizo el programa")
                #llamar a la funcion
                resultado= par_impar()
                print(resultado)
                