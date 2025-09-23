numero = int(input("digite um numero "))

ctd_in = 0

for i in range(0,numero):
    valor = int(input("digite um numero "))
    if 10 <= valor <= 20:
        ctd_in += 1
        
print(str(ctd_in) + " in")

ctd_out = int(numero - ctd_in)

print(str(ctd_out) + " out")