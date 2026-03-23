#TAREA 2
# TRABAJO CON EL TIPO DE DATO DE CADENA


#Imprimir string
myString = "This is a string"
print (myString)
#Imprimir tipo de dato
print (type (myString))

#Imprimimos myString asi porque es string + " is of the data type" es string
#Solo convertimos a string (type(myString))
print (myString + " is of the data type " + str (type (myString)))



firstString = "water"
secondString = "fall"
#concatenamos water+ fall
thirdString = firstString + secondString
print (thirdString)



#CADENAS DE ENTRADA O INPUT
#Antes con print solo imprimimos salida
#Con input aceptamos datos de entrada del usuario y podremos imprimirlos
name = input ("What is your name?")
print (name)

color = input ("What is your favorite color?")
animal = input ("What is your favorite animal?")

#DAR FORMATO A CADENAS
#Print solo imprime 1 variable
#print + format --> + variables
#Funcion .format () sirve para insertar variables dentro de un texto
#convierte todo a texto
#{} Denominados Place holders o espacios reservados
#{}, you like a {}{}! -->esos 3 espacios seran reemplazados por
#.format (name, color, animal)
# format, toma el string base, busca los {}, sustituye uno con lso valores que recibe
#devuelve nuevo string formateado
#La diferencia del ejercicio anterior está en:
#Unir strings manualmente (+ y str())
#Usar formateo automático (format() o f-string)

print ("{}, you like a {} {}!".format (name,color,animal))