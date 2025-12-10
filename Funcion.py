"""# FUNCION DENTRO DE OTRA FUNCION
# Definimos la función principal llamada 'chaufon'
def chaufon(name="joel", apellido="krilin"):
    # Dentro de 'chaufon' definimos una función interna llamada 'causayin'
    def causayin(planeta="siete"):
        # 'causayin' devuelve un saludo usando los valores de 'name', 'apellido' y 'planeta'
        return f"hola, {name} y {apellido} bienvenidos al planeta {planeta}"
    
    # Aquí llamamos a 'causayin' y retornamos su resultado
    return causayin()

# Llamamos a 'chaufon' sin pasar argumentos, así que usará los valores por defecto
# Guardamos el valor devuelto por la función en la variable 'mensaje'
mensaje = chaufon("pelotudo")

# Finalmente, imprimimos el resultado en pantalla
print(mensaje)

#Funciones del Lenguaje (built-in)

print(len("Joel"))
print(type("Joel"))
print("angel".capitalize ())

#variables globales y locales
celular = "Motorola"

def marca_celular():
    saludo="Hola"
    return f"{saludo}, mi celular es {celular}"
presentacion=marca_celular()
print(presentacion)

print(f"{saludo}, mi celular es {celular}")
# Estructura de datos: Listas
# Creamos una lista con números y una cadena de texto
mi_lista = [1, 4, 3, 2, 5, "hola"]
print(mi_lista)  # Muestra la lista inicial

# Agregamos un nuevo elemento (booleano True) al final de la lista
mi_lista.append(True)
print(mi_lista)  # Muestra la lista después de agregar True

# Eliminamos el elemento "hola" de la lista
mi_lista.remove("hola")
print(mi_lista)  # Muestra la lista sin "hola"

# Reemplazamos el elemento en la posición 5 (índice 5) por el texto "joel"
# En este punto, la posición 5 corresponde al valor True que agregamos antes
mi_lista[5] = "joel"
print(mi_lista)  # Muestra la lista con "joel" reemplazando a True

# Convertimos el texto en la posición 5 a mayúsculas usando .upper()
mi_lista[5] = mi_lista[5].upper()
print(mi_lista)  # Muestra la lista con "JOEL" en mayúsculas

mi_lista.insert(2,"nuevo")  # Insertamos "nuevo" en la posición 2
print(mi_lista)  # Muestra la lista después de la inserción

# Intentamos ordenar la lista de menor a mayor
# ❌ Esto dará error porque Python no puede comparar números (int) con texto (str)
mi_lista.sort()
print(mi_lista)  # Esta línea no se ejecutará por el error anterior

# Tuplas
tupla = (1, 2, 3, 4, 5, 5)

print(tupla.count(5))  # Cuenta cuántas veces aparece el número 5 → 2
print(tupla.index(3))  # Muestra la posición del número 3 → índice 2
print(tupla)           # Imprime toda la tupla

# Sets
conjuto ={1,"hola",3,4,5,5}
print(conjuto) #imprime todo el conjunto
conjuto.add("nuevo") #agrega un nuevo elemento al conjunto
print(conjuto) #imprime el conjunto con el nuevo elemento
conjuto.remove("nuevo") #elimina el elemento 3 del conjunto
print(conjuto) #imprime el conjunto sin el elemento 3

# Diccionarios
diccionario = { 
    "nombre": "joel",      # clave "nombre" con valor "joel"
    "apellido": "krilin",  # clave "apellido" con valor "krilin"
    "edad": 23,            # clave "edad" con valor 23
    "nombre": "angel"      # clave repetida, reemplaza el valor anterior
}

print(diccionario)          # muestra todo el diccionario
print(diccionario["nombre"])# muestra solo el valor de "nombre"

diccionario["nombre"] = "goku"  # cambia el valor de "nombre" a "goku"
print(diccionario)              # muestra el diccionario actualizado

del diccionario["apellido"]     # elimina la clave "apellido"
print(diccionario)              # muestra el diccionario sin "apellido"
"""
#longitud de una cadena de texto
joel1="pato monte"
joel2="perro"
print(len(joel1))

# slicing (porcionamiento de cadenas)
print(joel2[2:])
print(joel1[0:3])

#Busqueda
print("to" in joel1)
print("pe" in joel1)

#reemplazo
print(joel2.replace("o","a"))

#division
print(joel2.split("e"))

#Mayusculas, minusculas y letras en mayusculas al inicio de cada palabra    
print(joel1.upper())
print(joel2.lower())
print(joel1.title())
print(joel1.capitalize())

# Eliminar espacios en blanco al inicio y al final
angel="  hola angel  "
print(angel.strip())

#busqueda al principio y al final
print(angel.startswith(" "))
print(angel.endswith(" "))

#busqueda de posicion
print(angel.find("angel"))

#busqueda por ocurrencias
print(angel.count("a"))

#Formateo de cadenas
nombre = "joel"
lenguaje="python"
print("saludo: {}; lenguaje:{}".format(nombre,lenguaje))

#Interpolacion de cadenas (f-strings)
print(f"saludo:{nombre}; lenguaje:{lenguaje}")

#Transformacion de listas a cadenas y viceversa
lista="algo sabroso"
print(list(lista))

#Transformacion de lista en cadena
l1= ["hola","como",14,45,1.5]
lo=" ".join(map(str,l1))
print(lo)
print(type(lo))

#comprobaciones varias
numero="dfdsfds123"
print(numero.isalnum())
print(numero.isnumeric())
print(numero.isalpha())

alr="joel"
alr1="".join(sorted(alr))
alr2="".join(sorted(alr,reverse=True))
print(alr1)
print(alr2)

# Funciones con datos por herencia

def funcion_datos(my_list):
    asu = my_list
    asu.append("hola")

    my_list2=asu

    my_list2.append(50)
    print(asu)
    print(my_list2)
angel=["peras","manzanas"]
funcion_datos(angel)
print(angel)
    



