print("====================")
print("   MI CALCULADORA")
print("====================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo múmero: ")
        num2 = int(num2)
        print("Elresultado de la suma es",num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la resta es",num1 - num2)

    elif opcion == "3":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la multiplicación es",num1 * num2)

    elif opcion == "4":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la división es",num1 / num2)

    elif opcion == "5":
        print("¡Gracias por usar la calculadora!")
        break

    else:
        print("Opción incorrecta. Intenta nuevamente.")

    print("======================")
    print("     ¡HASTA PRONTO!")
    print("======================")






