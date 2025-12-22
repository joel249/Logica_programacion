
"""def myagenda():#funcion

    agenda ={ }#Diccionario vacio

    while True:#bucle
        print("\n--- Menú de la Agenda ---")
        print("1. Buscar contacto")
        print("2. Insertar contacto")
        print("3. Actualizar agenda")
        print("4. Eliminar contacto")
        print("5. Salir")
        
        def buscar_contacto():
            name = input("Ingrese el nombre para Buscar en la agenda: ")
            if name in agenda:
                print(f"El número de {name} es {agenda[name]}")
            else:
                print(f"El contacto {name} no se encuentra en la agenda.")
        def insertar_contacto():
            while True :
                    name = input("Ingrese el nombre para añadir a la agenda: ")
                    phone = input("Ingrese el número de telefono del nuevo contacto: ")
                    if phone.isdigit() and len(phone) > 0 and len(phone) <=9 :    
                        agenda[name]=phone
                        print(f"contacto {name} con número {phone} se a agregado a la agenda")
                        break
                    else:
                        print("Número de teléfono inválido. Debe contener solo dígitos y tener entre 1 y 9 caracteres.")
        def actualizar_contacto():
            while True:            
                    opcion= input("¿Desea actualizar  el nombre o el numero o salir? (1/2): ")
                    match opcion:
                            case "1":
                                nombre= input("Ingrese el nombre del contacto a actualizar: ")
                                if nombre in agenda:
                                    nombre_nuevo= input("Ingrese el nuevo nombre del contacto: ")
                                    agenda[nombre_nuevo]= agenda[nombre]
                                    del agenda[nombre]
                                    print(f"El contacto {nombre} ha sido actualizado a {nombre_nuevo}")

                            case "2":
                                name = input("Ingrese el nombre del contacto a actualizar: ")
                                if name in agenda:
                                    phone = input("Ingrese el nuevo número de teléfono: ")
                                    agenda[name] = phone
                                    print(f"El contacto {name} ha sido actualizado con el número {phone}")
                                else:
                                    print(f"El contacto {name} no se ha encontrado en la agenda")
                            case "salir":
                                print("Saliendo de la actualización de contactos.")
                                break
        def eliminar_contacto():
            name = input("Ingrese el nombre del contacto a eliminar: ")
            if name in agenda:
                del agenda[name]
                print(f"El contacto {name} ha sido eliminado de la agenda.")
            else:
                print(f"El contacto {name} no se encuentra en la agenda.")
        def salir():
            print("Saliendo de la agenda.")
            

        option = input("Seleccione una opción (1-5): ")
        match option:
            case "1":
                buscar_contacto()
            case "2":
                insertar_contacto()
            case "3":
                actualizar_contacto()
            case "4":
                eliminar_contacto()
            case "5":
                salir()
                break
            case _:
                print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")

myagenda()


def agregar_numeros():
    
    numero=[]
    def ingresar_numeros():
        for i in range(5):
            while True:
                random_num= input("ingrese un numero: ")
                if random_num.isdigit():
                    numero.append(int(random_num))
                    break
                else:
                    print("ingrese un numero x favor")
    ingresar_numeros()
    def mostrar_numeros():
        while True:
            buscar=input("Ingrese el numero que quiere contar: ")
            if buscar.isdigit():
                buscar=int(buscar)
                print(f"el numero {buscar} se repite {numero.count(buscar)} veces")
                break
            else:
                print("ingrese un numero valido")
    mostrar_numeros()
    while True:
        respuesta=input("si quiere volver a contar la veces que se repite un numero ingrese 'si', si no ingrese 'no': ")
        if respuesta=="si":
            mostrar_numeros()
        else:
            print("gracias por usar el programa")
            break

agregar_numeros() 

palabra= input("hola Ingrese un texto: ")

sin_espacio= palabra.replace(" ","")
contador = len(sin_espacio)
print(f"La frase {palabra} tiene {contador} caracteres sin contar espacios") 

import random
import numpy as np
#1
#1.1
def lista():
    numeros=[]
    for i in range(0,21):
        numeros.append(i)
    print(numeros)
lista()
#1.2
num=[random.random() for _ in range(10)]
print(num)
#
matriz_3x3 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("\nMatriz 3x3 con valores del 1 al 9:")
for fila in matriz_3x3:
    print(fila)

def angel(cosa1, cosa2):
    temp=cosa1
    cosa1=cosa2
    cosa2=temp
    return cosa1, cosa2
a=5
b=10
c,d=angel(a,b)
print(a,b)
print(c,d)

def joel(lasi1,lasi2):
    lasi1.append(100)
    temp=lasi1
    lasi1=lasi2
    lasi2=temp
    lasi2.append(700)
    return lasi1,lasi2
x=[1,2,3]
y=[4,5,6]
m,n=joel(x,y)
print(x,y)
print(m,n)

for i in range(100,0,-1):
    print(i)

def factorial(numeros):
    if numeros < 0:
        print("Los numero snegativos no son validos")
        return 0
    elif numeros == 0:
        return 1
    else:
        return numeros * factorial(numeros -1)
print(factorial(5))

def factorial(number:int):
    if number == 0:
        return 1
    elif number < 0:
        print("fofoof")
        return 0
    else:
        return number * factorial(number-1)
factorial=factorial(5)
print(f"Factorial de 5 es :{factorial}")
def fibnacci(number):
    if number <=0:
        print("ingrese un numero positivo")
        return 0
    elif number == 1:
        return 0
    elif number == 2:
        return 1
    else:
        return fibnacci(number -1) + fibnacci(number -2)
print(fibnacci(5))

#pila ultimo
lista=[]
lista.append(10)
lista.append(20)
lista.append(30)
print(lista)
listita= lista.pop()
print(listita)
print(lista)
#cola primero
lista1=[]
lista1.append(10)
lista1.append(20)
lista1.append(30)
print(lista)
listita= lista.pop(0)
print(listita)
print(lista)
#no elimina datos de la lista
carro = [1,2,3,4,5,5]
carro.append(4)
print(carro[len(carro)-1])#esto es opcional para verificar que es el ultimo
print(carro[-1])#esto es para verificar que es el ultimo


def fifo():
    rutas=[]
    while True:
        option=input("Ingrese la url o indique adelante atras o silir:")

        if option=="salir":
            print("Saliendo de un lugar")
            break
        elif option=="atras":
            if len(rutas)>1:
                rutas.pop()
                print(f"se ha regresado a la ruta anterior, estas en la rutas {rutas[len(rutas)-1]}")
            else:
                print("No hay rutas anteriores para regresar.")
        else:
            rutas.append(option)
            print(f"se a agregado la ruta:{rutas[len(rutas)-1]}, ")
fifo()

def queue():

    rutas=[]
    def mostrar_cola():   
            if len(rutas)== 0 :
                print("cola de impresion vacia")
            else:
                print(f"cola de impresion : {rutas}")
    while True:
        option=input("elige  las opciones: añadir documento, imprimir documento o salir: ")
        
        if option=="salir":
            print("Saliendo...")
            break
        elif option=="imprimir":
            if len(rutas)>0:
                eliminado=rutas.pop(0)
                print(f"se esta imprimiendo {eliminado}")
                mostrar_cola()
            else:
                mostrar_cola()
        elif option=="añadir":
            documento=input("ingrese el nombre del documento a añadir: ")
            rutas.append(documento)
            print(f"Se añadio el documento {rutas[len(rutas)-1]}")
            mostrar_cola()
    
queue()

def sumar(x):
    x = x + 50
    return f"Dentro de la función:{x}"

n = 10
o=sumar(n)
print(o)
print("Fuera de la función:", n)
# clases


class Persona:
    def __init__(self,nombre:str,apellido:str,edad:int,peso:float):
        self.nombre=nombre
        self.apellido=apellido
        self.edad=edad
        self.peso=peso
    def presentar(self):
        print(f"Hola mi nombre es {self.nombre} {self.apellido}, tengo {self.edad} años y peso {self.peso} kg.")
persona1=Persona("Joel","gabriel",18,70.5)
persona1.presentar()
persona2=Persona("Ana","Lopez",25,60.0)
persona2.presentar()

class stack:
    def __init__(self):
        self.stack=[]

    def push(self):
            item=input("Ingrese el elemento que desea agregar a la pila: ")
            self.stack.append(item)
    def pop(self):
            if len(self.stack)==0:
                print("La pila esta vacia, no se puede eliminar ningun elemento")
            else:
                eliminado=self.stack.pop()
                print(f"{eliminado} ah sido eliminado de la pila")
    def count(self):
            print(f"La pila tiene {len(self.stack)} elementos") 
    def print(self):
            if len(self.stack)==0:
                print("La pila esta vacia")
            else:
                for elementoo in reversed(self.stack):
                    print(elementoo)
mi_pila=stack()
while True:
    print("1. Agregar elemento a la pila (push)")
    print("2. Eliminar elemento de la pila (pop)")
    print("3. Contar elementos en la pila (count)")
    print("4. Mostrar elementos de la pila (print)")
    print("5. Salir del programa (exit)")

    opcion=input("Escriba una opción (1-5): ")
    match opcion:
        case "push":
                mi_pila.push()
        case "pop":
                mi_pila.pop()
        case "count":
                mi_pila.count()
        case "print":
                mi_pila.print()
        case "exit":
                print("Saliendo del programa.")
                break
        case _:
                print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")


class stack:
    def __init__(self):
        self.stack=[]

    def push(self):
            item=input("Ingrese el elmento que desea agregar a la pila: ")
            self.stack.append(item)
    def pop(self):
            if len(self.stack)==0:
                print("La pila esta vacia, no se puede eliminar ningun elemento")
            else:
                eliminado= self.stack[0]
                self.stack.pop(0)
                print(f"{eliminado} ah sido eliminado de la pila")
    def count(self):
            print(f"La pila tiene {len(self.stack)} elementos") 
    def print(self):
            print("Elementos en la pila:")
            for elementoo in self.stack:
                print(elementoo)
mi_pila=stack()
while True:
    print("1. Agregar elemento a la pila (push)")
    print("2. Eliminar elemento de la pila (pop)")
    print("3. Contar elementos en la pila (count)")
    print("4. Mostrar elementos de la pila (print)")
    print("5. Salir del programa (exit)")

    opcion=input("Escriba una opción (1-5): ")
    match opcion:
        case "push":
                mi_pila.push()
        case "pop":
                mi_pila.pop()
        case "count":
                mi_pila.count()
        case "print":
                mi_pila.print()
        case "exit":
                print("Saliendo del programa.")
                break
        case _:
                print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")

# Clase base: todos los animales tienen un nombre
class animal:
    def __init__(self, nombre: str):
        self.nombre = nombre  # Atributo común para todos

# Clase perro hereda de animal
class perro(animal):
    def sonido(self):
        print(f"{self.nombre} dice: Guau Guau!")  # Método propio

# Clase gato hereda de animal
class gato(animal):
    def sonido(self):
        print(f"{self.nombre} dice: Miau Miau!")  # Método propio


# --- PROGRAMA PRINCIPAL ---

# Pedimos el tipo de animal
animal_tipo = input("Ingrese el tipo de animal (perro/gato): ")

# Pedimos el nombre del animal
nombre = input("Ingrese el nombre del animal: ")

# Según lo que elija el usuario, creamos el objeto adecuado
if animal_tipo == "perro":
    mi_animal = perro(nombre)  # Creamos un perro
    mi_animal.sonido()         # Llamamos al método

elif animal_tipo == "gato":
    gato(nombre).sonido()      # Versión corta: crear + ejecutar sonido en 1 línea
"""
#ejercicio practicas de herencia
lista_empleados=[]
class empleado:
    def __init__(self,nombre:str,apellido:str,sueldo:float,departamento:str,id):
        self.nombre=nombre
        self.apellido=apellido
        self.sueldo=sueldo
        self.departamento=departamento
        self.id=id
    def presentar(self):
        print(f"Empleado: {self.nombre} {self.apellido}, Sueldo: ${self.sueldo}, departamento: {self.departamento}")
    def guardar_objeto(self):
        lista_empleados.append(self)
    
    


class jefe(empleado):
    def opciones(self):
        while True:
                print("-Opciones jefe-")
                print("1. Presentar jefe")
                print("2. mostrar empleados")
                print("-Salir-")

                opcion=input("Seleccione una opción (1-2): ")
                
                if opcion =="1":
                    self.presentar()#se usa self para llamar al metodo presentar de la misma clase
                elif opcion =="2":
                    self.mostrar_empleados()
                elif opcion =="salir":
                    print("Saliendo de las opciones del jefe.")
                    break
    def coordinar(self):
        print(f"{self.nombre}, {self.apellido} esta coordinando todo los proyectos")
    def mostrar_empleados(self):
        sub_jefe=[e for e in lista_empleados if e.departamento=="sub_jefe"]

        if len(sub_jefe)==0:
            print("no hay empleados asignados")
        else:
            for e in sub_jefe:
                print(f"- {e.nombre} {e.apellido} {e.sueldo} {e.proyecto}")
    

class sub_jefe(empleado):
    def __init__(self, nombre, apellido, sueldo, departamento,id,proyecto):
        super().__init__( nombre, apellido, sueldo,departamento,id)
        
        self.proyecto=proyecto
    def opciones(self):
        while True:
            print("-Opciones sub sub jefe-")
            print("1. Presentar sub jefe")
            print("2. mostrar empleados")
            print("3. mostrar proyecto")
            print("-Salir-")

            opcion=input("Seleccione una opción (1-3): ")
            
            if opcion =="1":
                self.presentar()
            elif opcion =="2":
                self.mostrar_empleados()
            elif opcion =="3":
                self.sub_jefe_proyecto()
            elif opcion =="salir":
                print("Saliendo de las opciones del sub jefe.")
                break
    def sub_jefe_proyecto(self):
        print(f"El sub jefe {self.nombre} {self.apellido} esta a cargo del proyecto: {self.proyecto}")
    def mostrar_empleados(self):
        programador=[e for e in lista_empleados if e.departamento=="programador"]
        if len(programador)==0:
            print("no hay empleados asignados")
        else:
            for e in programador:
                print(f"- {e.nombre} {e.apellido} {e.sueldo} {e.lenguaje}")
class programador(empleado):
    def __init__(self, nombre, apellido, sueldo,departamento,id, lenguaje):
        super().__init__( nombre, apellido, sueldo,departamento,id)
        self.lenguaje=lenguaje
    def opciones(self):
        while True:
            print("-Opciones programador-")
            print("1. Presentar programador")
            print("2. ver leguaje de programacion")
            print("-Salir-")

            opcion=input("Seleccione una opción (1-3): ")
            
            if opcion =="1":
                self.presentar()
            elif opcion =="2":
                self.mostrar_lenguaje()
            elif opcion =="salir":
                print("Saliendo de las opciones del programador.")
                break
    def mostrar_lenguaje(self):
        print(f"El programador {self.nombre} {self.apellido} programa en {self.lenguaje}")
##FUNCIONES PARA AGREGAR EMPLEADOS
def agregar_empleado():
        departamento=input("Ingrese el departamento(jefe/sub_jefe/programador): ")#nombre diferentes para tener varios objetos
        nombre=input("Ingrese el nombre su nombre : ")
        apellido=input("Ingrese el apellido : ")
        sueldo=input("Ingrese el sueldo : ")
        id=input("Ingrese su identificador: ")
        return nombre,apellido,sueldo,departamento,id


while True:
    options=input(" elija las opciones(1-3): ")
    print("1. AGREGAR UN EMPLEADO ")
    print("2. INGRESAR AL SISTEMA ")
    print("3. SALIR ")
    if options=="1":
        nombre,apellido,sueldo,departamento,id=agregar_empleado()#Desempaquetar los valores devueltos por la función
        if departamento == "jefe":
            identificador=jefe(nombre,apellido,sueldo,departamento,id)
            identificador.guardar_objeto()
            opciones_jefe=identificador.opciones()

        elif departamento == "sub_jefe":
            nombre_proyecto=input("Ingrese el nombre del proyecto: ")
            identificador1=sub_jefe(nombre,apellido,sueldo,departamento,id,nombre_proyecto)
            identificador1.guardar_objeto()
            opciones_sub_jefe=identificador1.opciones()
            
        elif  departamento== "programador":
            lenguaje=input("Ingrese el nombre de su lenguaje: ")
            identificador2=programador(nombre,apellido,sueldo,departamento,id,lenguaje)
            identificador2.guardar_objeto()
            opciones_programador=identificador2.opciones()
    elif options=="2":
        
        id_acceso=input("Ingrese su identificador para acceder al sistema: ")
        for empleado in lista_empleados:
            if empleado.id==id_acceso:
                print(f"Bienvenido {empleado.nombre} {empleado.apellido} al sistema.")
                empleado.opciones()
                break
        else:
            print("Identificador no encontrado. Acceso denegado")
           
"""  id=input("Ingrese su identificador para acceder al sistema: ")
        id_accesos=[e for e in lista_empleados if e.id==id]
        if len(id_accesos)> 0:
            empleado=id_accesos[0]
            print(f"Bienvenido {empleado.nombre} {empleado.apellido} al sistema.")
            empleado.opciones()
        else :
            print("Identificador no encontrado. Acceso denegado.")


try:
    print([1,2,3][3])
except Exception as e:
    print(f"se a producido un error:{type(e).__name__}",)

try:
    print(10/0)  
except Exception as e:
    print(f"se a producido un error:{type(e).__name__}",)


        
        
while True:      
    try:
        li=input("ingrese una lista de elementos separados por comas: ")
        lista=li.split(",")
        if len(lista)<3:
            raise IndexError("La lista debe tener al menos 3 elementos.")
        print(f"El tercer elemento de la lista es: {lista[2]}")
        break
        
        
    except IndexError as e:
        print(f"error:{e}")
while True:
        try:
            numero=int(input("ingrese un numero: "))
            indice=numero-1

            if numero<0 or indice>2 :#depende del indice de la lista(lista) que se quiera usar.
                raise IndexError("El numero debe estar entre 0 y 3")
            if numero==0:
                raise ZeroDivisionError("No se puede dividir entre cero")

            lista=["cacahuate",1,4.5]
            print(f"El elemento en la pocision {numero} es :{lista[indice]}")
            print(f"la division de 100/{numero} es :{100/numero}")
            break

        except ValueError as e:
            print("error:Ingrese solo números enteros.")
        except ZeroDivisionError as e:
            print(f"error:{e}")
        except IndexError as e:
            print(f"error:{e}")"""
