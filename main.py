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
  
