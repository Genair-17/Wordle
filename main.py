"""Wordle en consola (en inglés) con sistema de puntos y registro."""

# Librerías
import linecache
import random
from datetime import date


YELLOW = '\033[33m'
GREEN = '\033[32m'
RESET = '\033[0m'


def obtener_palabra():
    """Elige la palabra misteriosa desde un documento de palabras de 5
    letras.
    """
    num = random.randint(1, 2315)
    line = linecache.getline("wordles.txt", num)
    return line.rstrip()


def user_guess():
    """Pide al usuario una palabra de 5 letras."""
    guess = str(input())
    guess = guess.lower()
    return guess


def real_word_check(word):
    """Checa que sea una palabra real comparándola con el archivo."""
    words = open("allowed.txt", "r")
    content = words.read()
    if word in content:
        return word
    else:
        print("Not in word list. Try again")
        return "wrong"


def letter_count(guess):
    """Checa que la palabra sea de 5 letras.

    Se implementó la otra función para poder repetir hasta que el
    usuario introduzca una respuesta válida.
    """
    guess_num = len(guess)
    if guess_num == 5:
        guess = real_word_check(guess)
        return guess
    else:
        print("not a 5 letter word. Try again")
        return "wrong"


# Primero se descompone las palabras letra por letra en una lista.
# Manipulación de cadenas.
def word_decompose(word):
    """Convierte la palabra misteriosa en una lista de letras."""
    word_list = list(word)
    return word_list


# Manipulación de cadenas.
def guess_decompose(guess):
    """Convierte el intento del usuario en una lista de letras."""
    guess_list = list(guess)
    return guess_list


def letter_compare(guess_list, word_list, num):
    """Checa una letra del "guess" ante todas las letras de la palabra
    misteriosa.
    """
    if guess_list[num] == word_list[num]:
        letter_state = "correct"
    elif ((guess_list[num] == word_list[0])
            or (guess_list[num] == word_list[1])
            or (guess_list[num] == word_list[2])
            or (guess_list[num] == word_list[3])
            or (guess_list[num] == word_list[4])):
        letter_state = "partial"
    else:
        letter_state = "incorrect"

    return letter_state


def letter_coloring(guess_list,
                    l_s_l,
                    attempts):
    """Colorea las letras del intento.

    Si la letra existe en la palabra pero no está en la misma posición
    que en la original se colorea de amarillo, si la letra está en la
    posición correcta se colorea de verde.
    """
    hint_letter_list = []

    for i in range(5):
        if l_s_l[i] == "correct":
            hint_letter_list.append(f"{GREEN}{guess_list[i]}{RESET}")
        elif l_s_l[i] == "partial":
            hint_letter_list.append(f"{YELLOW}{guess_list[i]}{RESET}")
        else:
            hint_letter_list.append(guess_list[i])

    hint = "".join(hint_letter_list)

    print(f"{hint} <--Attempt number:", attempts)


def asigns_state(guess_list, word_list):
    """Asigna el estado de cada letra del intento."""
    l_s_l = []
    lenght = len(guess_list)
    for i in range(lenght):
        l_s_l.append(letter_compare(guess_list, word_list, i))

    return l_s_l


def makes_exeptions(l_s_l, guess_list,
                    num_exepcion, num1, num2, num3, num4):
    """Corrige los estados de letras repetidas respecto a una letra ya
    marcada como correcta.
    """
    if l_s_l[num_exepcion] == "correct":

        if ((guess_list[num_exepcion] == guess_list[num1])
                and (l_s_l[num1] != "correct")):
            l_s_l[num1] = "incorrect"

        elif ((guess_list[num_exepcion] == guess_list[num2])
                and (l_s_l[num2] != "correct")):
            l_s_l[num2] = "incorrect"

        elif ((guess_list[num_exepcion] == guess_list[num3])
                and (l_s_l[num3] != "correct")):
            l_s_l[num3] = "incorrect"

        elif ((guess_list[num_exepcion] == guess_list[num4])
                and (l_s_l[num4] != "correct")):
            l_s_l[num4] = "incorrect"

    return l_s_l[num1], l_s_l[num2], l_s_l[num3], l_s_l[num4]


def hint(word_list, guess_list, attempts):
    """Muestra la pista del intento y devuelve "win" o "lose"."""
    l_s_l = asigns_state(guess_list, word_list)

    if ((l_s_l[0] == "correct")
            and (l_s_l[1] == "correct")
            and (l_s_l[2] == "correct")
            and (l_s_l[3] == "correct")
            and (l_s_l[4] == "correct")):

        letter_coloring(guess_list, l_s_l, attempts)
        veredict = "win"

    else:
        # Se hacen excepciones a las letras que ya fueron designadas
        # como correctas, se colorean de gris, para evitar confusiones.

        l_s_l[1], l_s_l[2], l_s_l[3], l_s_l[4] = makes_exeptions(
            l_s_l, guess_list, 0, 1, 2, 3, 4)
        l_s_l[0], l_s_l[2], l_s_l[3], l_s_l[4] = makes_exeptions(
            l_s_l, guess_list, 1, 0, 2, 3, 4)
        l_s_l[0], l_s_l[1], l_s_l[3], l_s_l[4] = makes_exeptions(
            l_s_l, guess_list, 2, 0, 1, 3, 4)
        l_s_l[0], l_s_l[1], l_s_l[2], l_s_l[4] = makes_exeptions(
            l_s_l, guess_list, 3, 0, 1, 2, 4)
        l_s_l[0], l_s_l[1], l_s_l[2], l_s_l[3] = makes_exeptions(
            l_s_l, guess_list, 4, 0, 1, 2, 3)

        letter_coloring(guess_list, l_s_l, attempts)
        veredict = "lose"

    return veredict


# Puntos: a los cuántos intentos se logró la palabra = base de los
# puntos.
def suma_puntos_attempts(attempts, puntos):
    """Suma puntos según el número de intentos."""
    attempts = attempts - 1

    if attempts == 1:
        puntos = int(puntos + 60)
    elif attempts == 2:
        puntos = int(puntos + 50)
    elif attempts == 3:
        puntos = int(puntos + 40)
    elif attempts == 4:
        puntos = int(puntos + 30)
    elif attempts == 5:
        puntos = int(puntos + 20)
    elif attempts == 6:
        puntos = int(puntos + 10)
    return puntos


# Cuántas letras amarillas = x cantidad de puntos.
# Cuántas letras verdes = x+ cantidad de puntos.
def suma_puntos_letras(guess_list, word_list):
    """Suma puntos por letras correctas (4) y parciales (2)."""
    l_s_l = asigns_state(guess_list, word_list)
    puntos = 0
    for x in l_s_l:
        if x == "correct":
            puntos = puntos + 4
        if x == "partial":
            puntos = puntos + 2

    return puntos


# Crear archivo con log de intentos y puntos.
def abre_archivo():
    """Imprime en consola el contenido del registro."""
    f = open("registro.txt", "r")
    print(f.read())
    f.close()


def escribe_score(puntos):
    """Pide el nombre y agrega el puntaje al registro."""
    puntos = str(puntos)
    nombre = str(input("escribe tu nombre\n"))
    fecha = str(date.today())

    puntos_str = nombre + " " + puntos + " " + fecha

    f = open("registro.txt", "a")
    f.write(puntos_str + "\n")
    f.close()


def convierte_arch_mat(archivo):
    """Convierte el archivo en una matriz de renglones separados."""
    f = open(archivo, "r")
    mat_puntos = []
    lines = f.readlines()

    for line in lines:
        if line.strip() != "":
            lista = line.split()
            mat_puntos.append(lista)

    f.close()
    return mat_puntos


def ordena_matriz(matriz):
    """Ordena la matriz de mayor a menor puntaje."""
    matriz.sort(key=lambda x: int(x[1]), reverse=True)
    return matriz


def regresa_archivo(matriz):
    """Reescribe el registro con la matriz ordenada."""
    parrafo = ""

    for linea in matriz:
        renglon = ""

        for element in linea:
            renglon = renglon + str(element) + " "

        parrafo = parrafo + renglon + "\n"

    f = open("registro.txt", "w")
    f.write(parrafo)
    f.close()


def crea_loop(puntos):
    """Guarda el puntaje y permite volver a jugar."""
    ans_2 = input("Quieres guardar tu puntaje? S/N\n")

    if ans_2.lower() == "s" or ans_2.lower() == "si":
        escribe_score(puntos)
        print("El registro de puntajes es:")
        puntos_mat = convierte_arch_mat("registro.txt")
        puntos_mat = ordena_matriz(puntos_mat)
        regresa_archivo(puntos_mat)
        abre_archivo()

    ans_1 = input("quieres jugar de nuevo ? S/N\n")

    if ans_1.lower() == "s" or ans_1.lower() == "si":
        main()


def main():
    """Función principal del juego."""
    print("Bienvenido a wordle, \nhay una palabra misteriosa de 5 letras "
          "que tienes que encontrar,"
          "\npara esto escribe palabras de 5 letras y te indicaremos con "
          "colores algunas pistas para ayudarte"
          "\namarillo = la letra esta en la palabra pero no en el lugar "
          "que indicaste"
          "\nverde = la letra este en la palabra y en el lugar indicado"
          "\nblanco = la letra no esta en la palabra"
          "\nEl juego de wordle se juega en ingles")

    # Se repite el proceso de pedir palabra y checar hasta que haya
    # sucedido el ciclo 5 veces (5 intentos).

    word = obtener_palabra()
    attempts = 1
    veredict = "lose"
    puntos = 0

    while attempts < 7 and veredict == "lose":

        guess = user_guess()
        valid_word = letter_count(guess)

        if valid_word != "wrong":

            word_list = word_decompose(word)

            guess_list = guess_decompose(guess)

            veredict = hint(word_list, guess_list, attempts)

            puntos = puntos + suma_puntos_letras(guess_list, word_list)
            attempts = attempts + 1

    if veredict == "win":
        print("you win !")
        puntos = puntos + suma_puntos_letras(guess_list, word_list)

    else:
        # Si el ciclo termina y no ha adivinado la palabra se revela la
        # palabra y el usuario pierde.
        print("you lose, the word was", word)

    if puntos > 100:
        putnos = 100

    puntos = suma_puntos_attempts(attempts, puntos)
    print("puntos: ", puntos)

    crea_loop(puntos)


main()
