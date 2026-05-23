#pedimos los dos numeros al usuario y los  trasformamos en numeros reales (float)
numero1 = float(input("ingrese el primer numero:"))
numero2 = float(input("ingrese el segundo numero:"))
#menu simple
print("¿que operacion quieres realizar?")
print("1, suma")
print("2, resta")
print("3 multiplicacion")
print("4 division")
opcion = input("ingrese el numero de la operacion:")
if  opcion == "1":
    resultado = numero1 + numero2
    print("resultado de la suma es ", resultado)
    
elif opcion == "2":
    resultado = numero1 - numero2
    print("resultado de la resta es", resultado)

elif opcion == "3":
    resultado = numero1 * numero2
    print("resultado de la multiplicacion", resultado)
  
elif opcion == "4":
    if numero2 == 0:
        print("no se puede dividir por 0") 
    else:
        resultado = numero1 / numero2
        print("resultado de la division", resultado)
        
    
