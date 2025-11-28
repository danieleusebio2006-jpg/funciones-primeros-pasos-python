def analizar_numero
    # analiza si un numero es positivo,negativo o neutro
    args:
    numero: el numero a analizar 
    return:
    un string indicando si el numero es positivo,negativo o neutro
    if numero > 0
        return "el numero es positivo"
    elif numero == 0
        return "el numero es neutro"
    else:
        return "el numero es negativo"
    #llamar a la funcion
    print("digite un numero: ")
    num= int( input())
    resultado = analizar_numero
    print(resultado)
