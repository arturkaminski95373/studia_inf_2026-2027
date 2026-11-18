for i in range(10):
    print(i + 1)

a = 0
for i in range(100):
    a += (i + 1)
print(a)

lista = ["Jabłko", "Banan", "Pomarańcza", "Winogrona", "Brzoskwinia"]
for o in lista:
    print(o)

b = input("Napisz słowo: ")
for i in b:
    print(i)

for i in range(10):
    print((i + 1)**2)

import random
a = 11
r = random.randint(1, 10)
while a != r:
    a = eval(input("Podaj liczbę"))

a = 0
while a <= 20:
    print(a)
    a += 2

a = 0
even = True
for i in range(101):
    if even :
        a += i
    even = not even
print(a)

lista = []
for i in range(5):
    print("Podaj element listy nr", i + 1)
    lista.append(input())
b = input("podaj element do usunięcia")
while lista.count(b) == 0:
    b = input("podaj element do usunięcia")
print(lista)
lista.remove(b)
print(lista)

a = eval(input("Podaj liczbę"))
while a >= 0:
    print(a)
    a -= 1

a = 1
wynik = 0
while a != 0:
    a = eval(input("Podaj liczbę"))
    wynik += a
print(wynik)