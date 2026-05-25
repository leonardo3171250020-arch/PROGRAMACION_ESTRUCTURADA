'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Sin funciones

'''
#Mi solucion

print ("\033c")
num=int(input("Tabla de multiplicar a imprimir: "))
print (f"{num} x 1 = {num*1}")
print (f"{num} x 2 = {num*2}")
print (f"{num} x 3 = {num*3}")
print (f"{num} x 4 = {num*4}")
print (f"{num} x 5 = {num*5}")
print (f"{num} x 6 = {num*6}")
print (f"{num} x 7 = {num*7}")
print (f"{num} x 8 = {num*8}")
print (f"{num} x 9 = {num*9}")
print (f"{num} x 10 = {num*10}")
input ("Presione enter para terminar el programa: ")
print ("\033c")

#Solucion de clase

print ("\033c")
num_tabla=int(input("Dame un numero para obtener la tabla de multiplicar: "))

num=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

multi=num_tabla*num
print (f"{num_tabla} X {num} = {multi}")
num+=1

input ("Presione enter para terminar el programa: ")
print ("\033c")
"""
#Problema 2
'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Con estructuras de control for con decrementos de 10
  2.- Sin funciones

'''
"""
#Mi solucion
num_tabla=int(input("Numero de la tabla de multiplicar: "))
for num in range (100,9,-10):
  num=num/10
  multi=num_tabla*num
  print (f"{num_tabla} X {num} = {multi:.0f}")
  num=num*10
input("Presiona enter para finalizar el programa: ")
print("\033c")

#Clase
num_tabla=int(input("Numero de la tabla de multiplicar: "))
num=0
for i in range (100,0,-10):
  multi=num_tabla*num
  print (f"{num_tabla} X {num} = {multi:.0f}")
  num+1
input("Presiona enter para finalizar el programa: ")
print("\033c")
"""
'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Con estructuras de control while con decrementos de 10
  2.- Sin funciones

'''

"""
num_tabla=int(input("Numero de la tabla de multiplicar: "))
i=100
num=0
while i>=0:
  multi=num_tabla*num
  print (f"{num_tabla} X {num} = {multi}")
  num+=1
  i-=10
input("Presiona enter para finalizar el programa: ")
print("\033c")
"""
#Problema 3
'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control 
  2.- Con funciones

'''
"""
num_tabla=int(input("Dame un numero para obtener la tabla de multiplicar: "))

num=1

def tabla(num_tabla,num):
  multi=num_tabla*num
  print (f"{num_tabla} X {num} = {multi}")
  num+=1
  return (num)

num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
num=tabla(num_tabla,num)
input("Presiona enter para finalizar el programa: ")
print("\033c")
#Problema 4
'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Con estructuras de control 
  2.- Con funciones

'''
num_tabla=int(input("Dame un numero para obtener la tabla de multiplicar: "))

num=1

def tabla(num_tabla,num ):
  for num in range (1,11):
    multi=num_tabla*num
    print (f"{num_tabla} X {num} = {multi}")

tabla(num_tabla,num)