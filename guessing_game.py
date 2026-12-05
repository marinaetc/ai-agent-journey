import random
secret = random.randint(1,10)
guess = 0
while guess != secret:
    guess = int (input ("guess a number between 1 and 10:"))
    if guess < secret:
        print ("too low")
    elif guess > secret:
        print ("too high")
print ("correct!, the number was ", secret)