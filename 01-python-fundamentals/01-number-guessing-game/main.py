import random 

#random number generator
random_number=random.randint(1, 100)


number_of_attempts=0
#loop to check 
while number_of_attempts<=5:
    try:
        guessed_number=int(input('Guess the number: '))
    except ValueError:
        print('Please enter a valid number!')
        continue
    
    if random_number==guessed_number:
        print('-----BINGOOO!!!!------')
        print(f'You guessed the number {random_number} right')
        print(f'Your number of attemps: {number_of_attempts}')
        break
    elif guessed_number>100 or guessed_number<1:
        print('Please guess between 1 and 100')
    #lower
    elif random_number>guessed_number:
        print(f"haha hard isn't it your guess {guessed_number} too low!!!!")
        number_of_attempts+=1
        if number_of_attempts==5 and guessed_number!= random_number:
            print(f'You Lost!!! You exceded the number of attempts random number was {random_number}')
            break
    #higher
    elif random_number<guessed_number:
        print(f"haha hard isn't it your guess {guessed_number} too high!!!!")
        number_of_attempts+=1
        if number_of_attempts==5 and guessed_number!= random_number:
            print(f'You Lost!!! You exceded the number of attempts random number was {random_number}')
            break

    

