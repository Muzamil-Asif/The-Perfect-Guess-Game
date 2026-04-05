import random

number = random.randint(1, 101)

guess = -1
guesses = 0

while (guess != number):
    guess = int(input('\nPlease Guess a Number between 1-100: '))
    if (guess > number):
        print('Lower Number Please')
        guesses += 1
    elif (guess < number):
        print('Upper Number Please')
        guesses += 1

print(f'\nPerfect, you guessed the number {number} in {guesses} attempts.\n')


