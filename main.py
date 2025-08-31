import random

RANDOM_RANGE = (1, 500)

def generate_number():
  return random.randint(RANDOM_RANGE[0], RANDOM_RANGE[1])

def check_guess(guess, secret_number):
  if guess < secret_number:
    return "too low!"
  elif guess > secret_number:
    return "too high!"
  else:
    return "correct uwu"
  
def play_game():
  secret_number = generate_number()
  print("Adivina el numero!")
  print(f"estoy pensando en un numero entre {RANDOM_RANGE[0]} y {RANDOM_RANGE[1]}.")

  while True:
      try:
        user_guess = int(input("Ingresa tu numero: "))
        result = check_guess(user_guess, secret_number)
        print(result)
        if result == "correct uwuw":
          break
      except ValueError:
        print("El valor que ingresaste es invalido, por favor ingresa un numero.")
play_game()