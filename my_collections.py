#TAREA 4
#TRABAJO CON LISTAS, TUPLAS Y DICCIONARIOS


#Creacion de la lista
myFruitList = ["apple", "banana", "cherry"]
print (myFruitList)
#imprimir tipo -->lista
print (type(myFruitList))


#Acceso a lista por posicion
#[] para acceder a este elemento de la lista
print(myFruitList[0])
print(myFruitList[1])
print (myFruitList[2])


#Modificacion de valores de una lista
#Cambiar "cherry" por "orange"
myFruitList [2] = "orange"
print (myFruitList)


###------------PRESENTAR TIPO DE DATO TUPLA ----------------------
#Tupla, similar a lista pero NO se puede cambiar.
#Dato que No se puede cambiar después de su creacion se llama -->INMUTABLE
#Se utilizan parentesis () y  no corchetes []
myFinalAnswerTuple = ("apple", "banana", "pineaple")
print (myFinalAnswerTuple)
print (type(myFinalAnswerTuple))

#Acceder a tupla por posicion
print (myFinalAnswerTuple[0])
print (myFinalAnswerTuple[1])
print (myFinalAnswerTuple[2])


####--------------PRESENTAR TIPO DE DATO DE DICCIONARIO----------------
#Diccionario: Lista cuyas posiciones tienen nombres asignados (claves)
#Por ejemplo la lista muestra la fruta favorita de distintas personas
#
myFavoriteFruitDictionary = {
    "Akua" : "apple",
    "Sanvi": "banana",
    "Paulo": "pineapple"
}
print (myFavoriteFruitDictionary)
print (type(myFavoriteFruitDictionary))

#Acceso al diccionario por nombre
print (myFavoriteFruitDictionary["Akua"])
print(myFavoriteFruitDictionary["Sanvi"])
print(myFavoriteFruitDictionary["Paulo"])
