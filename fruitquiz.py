import random
class fruitquiz:
    def __init__(self):
        self.fruits = {'apple': 'red', 'banana': 'yellow', 'grape': 'purple', 'orange': 'orange', 'kiwi': 'brown'}
    def quiz(self):
        fruit, color = random.choice(list(self.fruits.items()))
        print (f"What color is a/an {fruit}?")
        answer = input("Your answer: ")
        if answer.lower() == color:
            print ("Correct!")
        else:
            print (f"Wrong! The correct answer is {color}.")
        print ("Type 1 to continue or 0 to quit.")
        if input() == '1':
            self.quiz()
        elif answer == '0':
            print ("Thanks for playing!")
            return
        else:
            print ("Invalid input. Exiting the game.")
            return
print ("Fruit Color Quiz")
quiz_game = fruitquiz()
quiz_game.quiz()