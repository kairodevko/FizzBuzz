# Cree un programa que muestre los números de [1-100]
# Truco:
# Para múltiplos de 3, imprime "Fizz" en lugar del número.
# Para múltiplos de 5, imprime "Buzz" en lugar del número.
# Para múltiplos de 3 y 5, imprime "FizzBuzz"

# x = valor (numeros 1 - 100)

for x in range(1, 100):
    if x % 3 == 0 and not x % 5 == 0:
        print('Fizz')
    elif x % 5 == 0 and not x % 3 == 0:
        print('Buzz')
    elif x % 3 == 0 and x % 5 == 0:
        print('FizzBuzz')
    else:
        print(x)

    