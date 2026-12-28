import numpy as np  # noqa: F401, I001, RUF100
import random as rndm

# Aufgabe 1
def dynamic_range(start, stop, step):
  
  # Continue generating values as long as 'start' is less than 'stop'
    while start != stop:
      
        yield start
        # Increment 'start' by 'step' for the next iteration
        start += step
        # step+=1
        
# Aufgabe 2
def zahlenspanne():
    attempt = 1
        # a
    while(True):
        a = int(input("Gimme a number between 0 and 10: "))
        if a >= 0 and a <=10:
            print("Attempt a = ", attempt)
            attempt = 1
            break
        else:
            print("Try again")
            attempt+=1
    
    # b
    while(True):
        a = int(input("Gimme a number bigger than 20: "))
        if a >= 20:
            print("Attempt b = ", attempt)
            attempt = 1
            break
        else:
                print("Try again")
                attempt+=1
    
    # c
    while(True):
        a = int(input("Gimme a number dividable by 5: "))
        if a % 5 == 0:
            print("Attempt c = ", attempt)
            attempt = 1
            break
        else:
                print("Try again")
                attempt+=1
    return 0
        
# Aufgabe 3
def sum_n_negativ():
    summ = 0
    counter = 0
    while(True):
        a = int(input("Gimme a number: "))
        if a >= 0:
            summ += a
            counter += 1
            print("Sum:",summ," Counter:", counter)
        else:
            print("ValueError")
            break
    return 0
            
# Aufgabe 5
def gamba():
    zufallszahl = rndm.randint(1,100)
    attempt = 5
    while(True):
        a = int(input("Enter a number: "))
        if a < 0 or a > 100:
            print("ValueError")
            break
        if a > zufallszahl:
            attempt -=1
            if attempt <= 0:
                print("you fail. Correct number is: ", zufallszahl)
                break
            print("Die Zahl ist zu gross")
            print("Versuche: ", attempt)
        elif a < zufallszahl:
            attempt -=1
            if attempt <= 0:
                print("you fail. Correct number is: ", zufallszahl)
                break
            print("Die Zahl ist zu klein")
            print("Versuche: ", attempt)
        else:
            print("Correct Ding ding ding!")
            break
            
        

if __name__ == "__main__":
    
    # Aufgabe 1
    # for i in dynamic_range(0,100,1):
    #     print(i, end=(" "))
    # li = list(map(int,input("gebe a,b und s ein:").split()))
    # if (li[1] < li[0] and li[2] > 0) or (li[2] == 0) or (li[1] > li[0] and li[2] < 0):
        # print("ValueError")
    # else:
        # for i in range(li[0],li[1],li[2]):
            # print(i, end=(" "))
    
    # Aufgabe 2
    # zahlenspanne()
    
    # Aufgabe 3
    # sum_n_negativ()
    
    # Aufgabe 5
    gamba()