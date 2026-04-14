# print("Ingrese su nombre")
# nombre=input()
# edad=int(input("Ingrese su edad: "))


# print("Hola", nombre, "su edad es", edad)

# if edad>=18:
#     print("Es mayor de edad")
# else:
#     print("Es mayor de edad")

# # Solicitar un numero al usuario y
# # Vaalidar si el numero es positivo

# num=int(input("Ingrese un numero: "))

# if num>0:
#     print("El numero es positivo")
# else:
#     print("El numero es negativo")

# # promediar 3 numeros

# n1=int(input("Ingrese un numero"))
# n2=int(input("Ingrese otro numero"))
# n3=int(input("Ingrese otro numero"))
# prom=(n1+n2+n3)/3
# print("El promedio es", round(prom, 1))

# # promediar 3 numeros decimales

# n1=float(input("Ingrese un numero"))
# n2=float(input("Ingrese otro numero"))
# n3=float(input("Ingrese otro numero"))
# prom=(n1+n2+n3)/3
# print("El promedio es", round(prom, 1))

# if prom>=4:
#     print("El alumno aprobó")
# else:
#     print("El alumno reprobó")

# Tienda if anidado
# print( "1.- Cereal 2000")
# print( "2.- Lechuga 1800")
# print( "3.- Leche 1000")
# print( "Seleccione su producto")
# op=int(input())
# if op==1:
#     print("El valor a pagar es ", 2000*1.19)
# else:
#     if op==2:
#         print("El valor a pagar es ", 1800*1.19)
#     else:
#         if op==3:
#             print("El valor a pagar es ", 2000*1.19)
#         else:
#             print("Opción inválida")

#tienda if , elif, else
print( "1.- Cereal 2000")
print( "2.- Lechuga 1800")
print( "3.- Leche 1000")
print( "Seleccione su producto")
op=int(input())
if op==1:
    print("El valor a pagar es ", 2000*1.19)
elif op==2:
    print("El valor a pagar es ", 1800*1.19)
elif op==3:
    print("El valor a pagar es ", 2000*1.19)
else:
    print("Opción inválida")

