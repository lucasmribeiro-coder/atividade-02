contagem = 0
lista = []
for i in range(0,5):
    test =  int(input("digite o primeiro numero "))
    if test % 2 == 0:
        contagem += 1
        lista.append(test)

print(lista)
print(contagem)


