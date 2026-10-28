napis = input("podaj zdanie")
a = napis.count("a") + napis.count("A")
print(a)

wyraz = input("Podaj wyraz")
zaryw = ""
for i in wyraz:
    zaryw = i + zaryw
print(zaryw)

zdanie = input("Podaj zdanie")
zdanie = zdanie.replace(" ", "_")
zdanie = zdanie.upper()
print(zdanie)