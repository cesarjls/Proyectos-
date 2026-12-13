import random
import string

try:
    arch=open('INTENTOS REGISTRADOS'+'.txt','a') #Abre un archivo completamente nuevo para meter los datos de la ronda
    arch.close() #Cierra el archivo
except FileNotFoundError: #Crea el archivo en el caso de que el usuario no lo tenga en sus archivos
    arch=open('INTENTOS REGISTRADOS'+'.txt','w')
    arch.close() #Cierra el archivo

nom=input("Ingresa tu nombre: ") #Guarda el nombre del jugador
Ronda=1 #inicia el contador de Rondas
    
arch=open('INTENTOS REGISTRADOS'+'.txt','a') #Abre el archivo para escribir en el
linea='\n\nNombre del usuario: '+nom+'\nRonda '+str(Ronda)+' \n' #Crea la primera linea de texto para el archivo donde indica el nombre del usuario y el numero de ronda
arch.write(linea) #Escribe la linea en el archivo
arch.close() #Cierra el archivo
    
print("Bienvenido a nuestro juego! Esto es una sopa de letras, donde puedes elegir entre 3 dificultades de sopas.") #Mensaje de bienvenida
quieres_jugar = 1 #Comienza el ciclo para indicar que el usuario quiere jugar, ahora mismo solo sirve para iniciar el programa
while quieres_jugar == 1: #Empieza el ciclo, el jugador puede repetir el juego cuantas veces quiera
    def menu(): #Funcion que presenta el menu de juego
        print("\nSeleccione el tipo de dificultad:")
        print("Escriba 1 para fácil")
        print("Escriba 2 para medio")
        print("Escriba 3 para díficil")
    
    while True: #Crea un ciclo donde el codigo no puede seguir hasta que el usuario inserte una de las opciones del menu correctas
        menu() #Llama a la funcion de menu, muestra el menu
        dificultad = int(input("\nIngrese el nivel de dificultad: ")) #Input donde el usuario debe ingresar el nivel de dificultad en el que quieren jugar

        if dificultad == 1: # Condición si la dificultad ingresada es 1
            filas = 5  #Asigna la cantidad de filas que tiene el nivel 1
            columnas = 5 #Asigna la cantidad de columnas que tiene el nivel 1
            palabras = ["PERA", "MORA", "UVA"] #Lista de palabras para el nivel 1
            break #Rompe el ciclo while para que el codigo siga ejecutandose
        elif dificultad == 2: #Condicion si la dificultad ingresada es 2
            filas = 10 #Asigna la cantidad de filas que tiene el nivel 2
            columnas = 10 #Asigna la cantidad de columnas que tiene el nivel 2
            palabras = ["BOTELLA", "CUCHARA", "TENEDOR", "VASO"] #Lista de palabras para el nivel 2
            break #Rompe el ciclo while para que el codigo siga ejecutandose
        elif dificultad == 3: #Condicion si la dificultad ingresada es 3
            filas = 20 #Condicion si la dificultad ingresada es 3
            columnas = 20#Asigna la cantidad de columnas que tiene el nivel 3
            palabras = ["VALOR", "BIENES", "SERVICIOS", "BANXICO", "EFECTIVO", "TARJETAS", "BILLETE", "MONEDA", "PESO", "BANCO"] #Lista de palabras para el nivel 3
            break #Rompe el ciclo while para que el codigo siga ejecutandose
        else: #Da error si el usuario ingresa un valor que no es 1, 2 o 3, hace que el ciclo se repita
            print("\nOpción inválida. Por favor, elige 1, 2 o 3.\n") #Le indica al usuario que debe ingresar un valor correcto
        
    cuadricula = [[" " for i in range(columnas)] for i in range(filas)] #Crea la matriz que crea la cuadricula de juego, actualmente vacia

    def puede_colocar_horizontal(palabra, fila, col): #Funcion que determina si una palabra se puede colocar horizontalmente
        for i in range(len(palabra)): #Inicia un ciclo for que permite que el programa chequee que los espacios no tengan palabras ingresadas
            if cuadricula[fila][col + i] not in (' ', palabra[i]): #Chequea si se puede poner la letra en el espacio
                return False #Devuelve false para indicar que no es posible colocar la palabra en el espacio seleccionado por random
        return True #Devuelve TRUE para indicar que SI es posible colocar la palabra en el espacio seleccionado por random

    def puede_colocar_vertical(palabra, fila, col): #Funcion que determina si una palabra se puede colocar verticalmente
        for i in range(len(palabra)): #Inicia un ciclo for que permite que el programa chequee que los espacios no tengan palabras ingresadas
            if cuadricula[fila + i][col] not in (' ', palabra[i]): #Chequea si se puede poner la letra en el espacio
                return False #Devuelve false para indicar que no es posible colocar la palabra en el espacio seleccionado por random
        return True #Devuelve TRUE para indicar que SI es posible colocar la palabra en el espacio seleccionado por random

    def colocar_horizontal(palabra): #Funcion que coloca una palabra horizontal
        intentos = 0 #Inicia un contador de intentos para poder colocar la palabra en horizontal
        while intentos < 100: #Le da un rango amplio al programa para que siga intentando colocar la palabra random hasta que le salga true
            fila = random.randint(0, filas - 1) #Usa la libreria random para seleccionar una fila random en donde colocar esa palabra basada en el rango dado (se pone filas - 1 ya que en matrices se empieza a contar desde el 0) y lo guarda como una variable llamada filas
            col = random.randint(0, columnas - len(palabra)) #Usa la libreria random para seleccionar una columna random en donde empezar a colocar esa palabra basada en el rango dado (que en este caso es el largo de la palabra) y lo guarda como una variable llamada col; es la columna donde comienza a colocarse la palabra
            if puede_colocar_horizontal(palabra, fila, col): #Llama a la funcion que verifica si la palabra se puede colocar, esta devuelve true o false, solo se ejecuta el if si la condicion es true
                for i in range(len(palabra)): #inicia el ciclo for que coloca la palabra en las filas y columnas seleccionada por el random
                    cuadricula[fila][col + i] = palabra[i] #coloca la palabra en la posicion asignada letra por letra
                return True #Si se coloco la palabra, rompe el ciclo for y termina la funcion
            intentos += 1 #Si puede_colocar_horizontal devuelve false, le agrega 1 al contador de intentos
        return False #Si llega a los 100 intentos y no logra colocar la palabra, da error

    def colocar_vertical(palabra): #Funcion que coloca una palabra vertical
        intentos = 0 #Inicia un contador de intentos para poder colocar la palabra en vertical
        while intentos < 100: #Le da un rango amplio al programa para que siga intentando colocar la palabra random hasta que le salga true
            fila = random.randint(0, filas - len(palabra)) #Usa la libreria random para seleccionar una fila random en donde colocar esa palabra basada en el rango dado (en este caso es el largo de la palabra) y lo guarda como una variable llamada filas
            col = random.randint(0, columnas - 1) #Usa la libreria random para seleccionar una columna random en donde empezar a colocar esa palabra basada en el rango dado (columnas - 1 ya que en matrices se empieza a contar desde el 0) y lo guarda como una variable llamada col; es la columna donde se colocara la palabra
            if puede_colocar_vertical(palabra, fila, col): #Llama a la funcion que verifica si la palabra se puede colocar, esta devuelve true o false, solo se ejecuta el if si la condicion es true
                for i in range(len(palabra)): #inicia el ciclo for que coloca la palabra en las filas y columnas seleccionada por el random
                    cuadricula[fila + i][col] = palabra[i] #coloca la palabra en la posicion asignada letra por letra
                return True #Si se coloco la palabra, rompe el ciclo for y termina la funcion
            intentos += 1 #Si puede_colocar_horizontal devuelve false, le agrega 1 al contador de intentos
        return False #Si llega a los 100 intentos y no logra colocar la palabra, da error

    def crear_tablero(): #Define la funcion que termina de crear el tablero, coloca las letras a lo random donde hay espacios en blanco solamente
    
        if dificultad == 1: #Imprime la tematica del nivel 1
            print("\nLa tematica es: Frutas ")
        elif dificultad == 2: #Imprime la tematica del nivel 2
            print("\nLa tematica es: Utensilios ")
        elif dificultad == 3: #Imprime la tematica del nivel 3
            print("\nLa tematica es: Animales ")
        
        for palabra in palabras: #coge una palabra en la lista de palabras
            if random.choice([True, False]):  # al azar decide si colocar la palabra horizontal o vertical
                colocar_horizontal(palabra) #si da true el random anterior, se trata de colocar la palabra horizontal
            else: #si da false el random anterior, se trata de colocar la palabra vertical
                colocar_vertical(palabra)
 
        for r in range(filas): #empieza un for para leer la cuadricula por filas
            for c in range(columnas): #empieza un for para leer las columnas por filas
                if cuadricula[r][c] == ' ': #Le indica la condicion al programa para colocar una letra random solo si el espacio esta vacio en la cuadricula
                    cuadricula[r][c] = random.choice(string.ascii_uppercase) #Coloca una letra random en mayuscula usando la libreria string y la libreria random en la cuadricula

        print("\n") #Salto de linea por organizacion
        for fila in cuadricula: #Para cada fila en la cuadricula, que cree un salto de pagina para que se imprima bien la sopa
            print(" ".join(fila))
    
    crear_tablero() #llama a la funcion que cree el tablero
    
#Inicio del juego
    vidas = 3 #Determina la cantidad de vidas que tiene el usuario
    correctas = 0 #Inicia el contador de palabras correctas
    encontradas=[] #Crea lista de las palabras encontradas
    intento=0 #inicia el contador de intentos
            
    x = input("\nIngresa la palabra que encontraste: ") #Variable donde el usuario ingresa la palabra que encontro
    while vidas > 0: #Inicia un ciclo que se rompe solo si el usuario pierde las 3 vidas
        if x in palabras or x.upper() in palabras: #Condicion que indica que hacer al programa si la palabra que ingreso el usuario esta en la lista de palabras
            arch=open('INTENTOS REGISTRADOS'+'.txt','a') #Abre el archivo para escribir en el
            intento=intento+1 #Agrega 1 al contador de intentos
            linea='\nIntento '+str(intento)+': '+x+'; Cantidad de vidas: '+str(vidas) #Crea la linea del registro del intento x del usuario para agregarla al archivo
            arch.write(linea) #Escribe la linea en el archivo
            arch.close() #Cierra el archivo
                
            if x.upper() not in encontradas: #Condicion que le indica al programa que hacer si la palabra ingresada por el usuario es correcta y aun no habia sido encontrada
                correctas += 1 #Agrega 1 al contador de palabras correctas
                print("\nCorrecto!") #Le deja saber al usuario que encontro la palabra
                print("Palabras encontradas:", correctas, "de", len(palabras)) #Le deja saber al usuario cuantas palabras ha encontrado y cuantas debe encontrar
                y=x.upper() #Crea variable asegurandose de que la palabra se guarde en mayusculas
                encontradas.append(y) #Agrega la palabra a la lista de palabras encontradas
            else: #Condicion que le indica al programa que hacer si la palabra ingresada por el usuario ya ha sido encontrada (esta en la lista de encontradas)
                print("\nYa encontraste esa palabra, intenta otra") #Indica al usuario que ya encontro esa palabra y no puede meterla nuevamente, debe encontrar otra
                    
            if correctas == len(palabras): #Condicion si el usuario encontro todas las palabras
                print("Muchas felicidades!!") #Felicita al usuario y lo deja saber que gano
                vidas = 0 #Rompe el ciclo while y asigna nuevo valor a vidas
                arch=open('INTENTOS REGISTRADOS'+'.txt','a') #Abre el archivo para escribir en el
                linea='\nEl usuario gano la ronda de dificultad: '+str(dificultad)+' en '+str(intento)+' intentos\n' #Crea una linea que indica que el usuario gano esa ronda dentro del archivo
                arch.write(linea) #Escribe la linea en el archivo
                arch.close() #Cierra el archivo
                
            else: #Repite la creacion del tablero y le indica al usuario que debe seguir jugando
                crear_tablero()
                x = input("\nIngresa la palabra que encontraste: ") #nuevo valor de x para repetir el ciclo
            
        else: #Condicion que indica que hacer al programa si la palabra que ingreso el usuario NO esta en la lista de palabras
            arch=open('INTENTOS REGISTRADOS'+'.txt','a') #Abre el archivo para escribir en el
            intento=intento+1 #Agrega 1 al contador de intentos
            linea='\nIntento '+str(intento)+': '+x+'; Cantidad de vidas: '+str(vidas) #Crea la linea del registro del intento x del usuario para agregarla al archivo
            arch.write(linea) #Escribe la linea en el archivo
            arch.close() #Cierra el archivo
            
            vidas = vidas - 1 #Quita una vida al usuario
            print("\nEsa no es una de las palabras, intenta de nuevo") #Le indica al usuario que se equivoco
            print("Vidas Restantes:", vidas) #Le indica al usuario cuantas vidas le quedan
            if vidas == 0: #Condicion si se acaban las vidas
                print("FIN DEL JUEGO") #Deja saber al usuario que se acabo el juego
            else: #Repite la creacion del tablero y le indica al usuario que debe seguir jugando (Que aun no ha perdido)
                crear_tablero()
                x = input("\nIngresa la palabra que encontraste: ") #nuevo valor de x para repetir el ciclo
        
    quieres_jugar=int(input("\nIngresa 1 si quieres jugar de nuevo \nIngresa 0 si quieres salir del juego\nQue quieres? ")) #Pregunta al usuario si quiere seguir jugando, si el usuario ingresa 1 repite todo el codigo gracias al ciclo while el inicio
    if quieres_jugar==1: #Sirve para el registro de rondas en el archivo
        Ronda+=1
        arch=open('INTENTOS REGISTRADOS'+'.txt','a') #Abre el archivo para escribir en el
        linea='\nNombre del usuario: '+nom+'\nRonda '+str(Ronda)+' \n' #Crea la primera linea de texto para el archivo donde indica el nombre del usuario y el numero de ronda
        arch.write(linea) #Escribe la linea en el archivo
        arch.close() #Cierra el archivo
print("Gracias por jugar nuestro juego!") #Mensaje de agradecimiento al finalizar el juego
