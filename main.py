from random import randint

RANDOM_RANGE = (1, 500)
START_RANGE, END_RANGE = RANDOM_RANGE
CORRECT_MESSAGE = "correct uwu"

def generate_number():
    return randint(START_RANGE, END_RANGE)
def check_guess(guess, secret_number):
    if guess < secret_number:
        return "Too low!"
    elif guess > secret_number:
        return "Too high!"
    return CORRECT_MESSAGE
def get_menu_option():
    return input(f"Ingresa tu numero: ")
def play_game():
    secret_number = generate_number()
    print("Adivina el numero!")
    print(f"Estoy pensando en un numero entre {START_RANGE} y {END_RANGE}.")
    initial_input = input("Estamos por empezar el juego, si gustas salir presiona 'q' de lo contrario presiona enter: ")
    if initial_input.lower() == 'q':
        print("Has salido del juego. ¡Adiós!")
        return
    while True:
        user_input = get_menu_option()
        try:
            user_guess = int(user_input)
        except ValueError:
            print("Entrada inválida. Por favor, ingresa un número.")
            continue
        if not (START_RANGE <= user_guess <= END_RANGE):
            print(f"Por favor, ingresa un número dentro del rango de {START_RANGE} a {END_RANGE}.")
            continue
        result = check_guess(user_guess, secret_number)
        print(result)
        if result == CORRECT_MESSAGE:
            break
if __name__ == "__main__":
    play_game()