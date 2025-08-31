import random

RANDOM_RANGE = (1, 500)

def generate_number():
  return random.randint(RANDOM_RANGE[0], RANDOM_RANGE[1])