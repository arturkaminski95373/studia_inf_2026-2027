moja_lista = []
for i in range(10):
    print("podaj element nr", 1 + i)
    moja_lista.append(eval(input()))
maximum = moja_lista[0]
minimum = moja_lista[0]
for i in moja_lista:
    if i > maximum:
        maximum = i
    if i < minimum:
        minimum = i
print("maksymalny element listy to: ", maximum)
print("minimalny element listy to: ", minimum)

