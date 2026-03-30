   

class HumanBody:
    def __init__(self, name, age):
        self.name = name
        self.age = age

        def function(self):
            return f"{self.name} is {self.age} years old and has various functions like breathing, digestion, and movement."
        
class Heart(HumanBody):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.beats_per_minute= 70

        def pump_blood(self):
            return f"{self.name}'s heart pumps blood at {self.beats_per_minute} beats per minute."
        
class Lungs(HumanBody):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.breaths_per_minute = 12

        def breathe(self):
            return f"{self.name}'s lungs allow them to breathe at {self.breaths_per_minute} breaths per minute."
        
class Muscles(HumanBody):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.strength = "strong"

        def move(self):
            return f"{self.name}'s muscles are {self.strength} and allow them to move."
 
class Brain(HumanBody):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.intelligence = "high"

        def think(self):
            return f"{self.name}'s brain is {self.intelligence} and allows them to think and reason."
          
# Human class (Composition)
class Human:
    def __init__(self, name, age):
        self.body = HumanBody(name, age)
        self.heart = Heart(name, age)
        self.lungs = Lungs(name, age)
        self.muscles = Muscles(name, age)
        self.brain = Brain(name, age)

    def describe(self):
        print(self.body.function())
        print(self.heart.pump_blood())
        print(self.lungs.breathe())
        print(self.muscles.move())
        print(self.brain.think())

    