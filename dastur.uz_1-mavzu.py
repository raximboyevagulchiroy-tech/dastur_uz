# 1-misol
a = float(input("Kvadratning tomonini kiriting: "))
P = 4 * a
print(P)


# 2-misol
a = float(input("Kvadratning tomonini kiriting: "))
S = a**2
print(S)


# 3-misol
a = float(input("1-tomonni kiriting: "))
b = float(input("2-tomonni kiriting: "))
P = (a+b)*2
S = a*b
print("Perimetri:", P)
print("Yuzasi: ", S)


# 4-misol
d = float(input("Aylananing diametrini kiriting: "))
Pi = 3.14
L = Pi * d
print(L)


# 5-misol
a = float(input("Kubning yon tomonini kiriting: "))
V = a**3
S = 6*(a**2)
print("Hajmi: ", V)
print("Yuzasi: ", S)


# 8-misol
a=float(input("1-sonni kiriting: "))
b=float(input("2-sonni kiriting: "))
orta_arifmetik = (a+b)/2
print(orta_arifmetik)


# 9-misol
a = float(input("1-nuqtani kiriting: "))
b = float(input("2-nuqtani kiriting: "))
d = max(a,b) - min(a,b)
print("Orasidagi masofa: ", d)


# 10-misol
A = float(input("1-nuqtani kiriting: "))
B = float(input("2-nuqtani kiriting: "))
C = float(input("3-nuqtani kiriting: "))
AC = max(A, C) - min(A, C)
BC = max(B, C) - min(B, C)
kopaytma = AC * BC
print(kopaytma)


# 11-misol
x = float(input("x ning qiymatini kiriting: "))
y = 3*(x**6) - 6*(x**2) - 7
print(y)


# 12-misol
import math

alfa = float(input("Alfa burchakni gradusda kiriting (0 < alfa < 360): "))

alfa = math.radians(alfa)

print("alfa", alfa)

# 13-misol
Temperatura = input("Temperatura farengeytda berilgan: ")
T = (int(Temperatura) - 32)*(5/9)
print(Temperatura)


# 14-misol
X = float(input("konfetning massasi: "))
A = float(input("konfetning narxi: "))
Y = float(input("Necha kg olish kk?: "))

bir_kg_narx = X/A
Y_kg_narx = bir_kg_narx * Y

print(bir_kg_narx)
print(Y_kg_narx)


# 15-misol
X = float(input("konfetning massasi: "))
A = float(input("konfetning narxi: "))
Y = float(input("Necha kg olish kk?: "))

bir_kg_narx = X/A
Y_kg_narx = bir_kg_narx * Y
z = A*X -B*Y
X =float(input("shokoladning massasi(kg):"))
Y=float(input("konfetning massasi(kg):"))
A=float(input("shokoladning narxi(so'm):"))
B=float(input("konfetning narxi(so'm):"))

bir_kg_shokolad_narxi = A/X
bir_kg_konfet_narxi = B/Y
x = A/X-B/Y
print("shokolad konfetdan" , x, "so'm qimmat turadi")


# 16-misol
A = int(input("A sonini kiriting: "))
if A>0:
    print(True)
else:
    print(False)
A = int(input("A sonini kiriting: "))
if A % 2 != 0:
    print(True)
else:
    print(False)


# 17-misol
a = int(input("a tomonini kiriting: "))
b = int(input("b tomonini kiriting: "))
c = int(input("c tomonini kiriting: "))

if a+b>c and a+c>b and b+c>a:
    print("uchburchak yasash mumkin")
else:
    print("uchburchak yasash mumkin emas")

