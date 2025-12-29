# 1-masala
a = float(input("Kubning qirrasi a ni kiriting: "))

V = a ** 3
S = 6 * a ** 2

print(f"Kubning hajmi: {V}")
print(f"Kubning yon tomon yuzasi: {S}")

# 2-masala
import math

a = float(input("Uchburchakning birinchi kateti a: "))
b = float(input("Uchburchakning ikkinchi kateti b: "))

c = math.sqrt(a**2 + b**2)
S = (a * b) / 2

print(f"Uchburchakning gipotenuzasi: {c}")
print(f"Uchburchakning yuzi: {S}")

# 3-masala
import math

a = float(input("Birinchi son: "))
b = float(input("Ikkinchi son: "))

arif = (a + b) / 2
geo = math.sqrt(a * b)

print(f"O'rta arifmetik: {arif}")
print(f"O'rta geometrik: {geo}")

# 4-masala
import math

H = float(input("Tosh tushgan balandlik H: "))
g = 10

t = math.sqrt(2 * H / g)
print(f"Toshning uchish vaqti: {t} soniya")

# 5-masala
import math

a = float(input("Uchburchakning tomoni a: "))

S = (math.sqrt(3) / 4) * a**2
print(f"Teng tomonli uchburchakning yuzi: {S}")

# 6-masala
import math

L = float(input("Mayatnik uzunligi L: "))
g = 10

T = 2 * math.pi * math.sqrt(L / g)
print(f"Mayatnikning tebranish davri: {T} soniya")

# 7-misol
V1 = float(input("V1 hajmi (litr): "))
t1 = float(input("V1 harorati (°C): "))
V2 = float(input("V2 hajmi (litr): "))
t2 = float(input("V2 harorati (°C): "))

t = ((V1 + V2) * t2 + V1 * t1) / (2 * V1 + V2)
V = V1 + V2

print(f"Hosil bo'lgan suv hajmi: {V} litr")
print(f"Hosil bo'lgan suv harorati: {t} °C")

# 8-misol
R1 = float(input("R1 qarshilik (Ohm): "))
R2 = float(input("R2 qarshilik (Ohm): "))
R3 = float(input("R3 qarshilik (Ohm): "))

R = (R1 * R2 * R3) / (R1*R2 + R1*R3 + R2*R3)
print(f"Umumiy parallel qarshilik: {R} Ohm")

# 9-misol
x = float(input("x soni: "))
y = float(input("y soni: "))

result = (abs(x) - abs(y)) / (1 + abs(x*y))
print(f"Natija: {result}")

