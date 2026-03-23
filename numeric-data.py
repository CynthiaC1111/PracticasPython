#TAREA 2 
#TIPOS DE DATOS NUMERICOS

# escribir en terminal python3
#En terminal ingresar y ver el resultado
#2+2
#4-2
#2+2
#4/2
#en terminal para salir poner  quit ()
#
# 
print ("Python has three numeric types: int, float, and complex")

#Tambien se puede ejecutar en terminal con python3 <sustituir nombre del archivo>
#En este caso, poner en terminal  pyhton3 numeric-data.py



#Definir nombre de la variable
myValue= 1
#imprimir valor de myvalue
print (myValue)

#Para obtener el tipo de dato en la variable, usar funcion type ()
print(type(myValue)) #imprime int porque es 1

#############Ejemplos YO
#nameMascota = "Solovino"
#print (nameMascota)
#print (type (nameMascota)) #imprime String

#nameTienda = "3B" ## 3b entre comillas string, quitar comillas es complex
#print (nameTienda)
#print (type(nameTienda))# imprime string
#############

##IMPRIMIR VARIABLE INT
print (str (myValue)+ " is of the data type " + str (type(myValue)))
#print (str (nameMascota) + " es buen perro " + str (type(nameMascota)))
#print (str (nameTienda) + " es muy barato " + str (type(nameTienda)))

##IMPRIMIR VARIABLE COMPLEX
myValue= 5j
print (myValue)
print (type (myValue)) #Es tipo de dato "complex"
print (str (myValue)+ "is of the data complex " + str (type(myValue)))

#IMPRIMIR BOOLEAN
myValue = True
print (myValue)
print (type (myValue))

## myValue, la he usado para diferentes tipos de dato
## funciona porque python es tipado dinamico
## en java no funcionaría porque es tipado estatico
## Tipado Dinamico= Las variables se reasignan
# Ejemplo: myValue=1 myValue=5j my Value= True,
# Valía 1 --> despues vale 5j ---> y despues vale True

##Tipado Estatico = Las variables no se reasignan
# Ejemplo: myValue=1 myValue=5j my Value= True -->MAL
# Deben ser: int myValue=1;  double myOtherValue="5j"; boolean myBoolean = true;