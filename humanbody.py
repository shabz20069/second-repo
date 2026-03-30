BodyPart.py

class BodyPart:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight

    def eat(self, food):
        print(f"{self.name} is eating {food}.")

    def sleep(self, hours):
        print(f"{self.name} is sleeping for {hours} hours.")

    def exercise(self, activity):
        print(f"{self.name} is exercising by doing {activity}.")