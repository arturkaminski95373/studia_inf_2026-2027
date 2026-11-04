moja_lista = []
for i in range(10):
    print("podaj element nr", 1 + i)
    moja_lista.append(input())
c = moja_lista.count(input("podaj jeden z elementów listy"))
print("ten element pojawia się" ,c ,"razy")
idx = eval(input("podaj numer indeksu do usunięcia"))
element = moja_lista.pop(idx)
print("usunięto", element, "z listy")
print("lista po usunięciu elementu: ", moja_lista)