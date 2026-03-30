class Heart:
    def __init__(self):
        self.beats_per_minute = 72

    def beat(self):
        return "Heart is beating"


class Brain:
    def __init__(self):
        self.intelligence_level = "Normal"

    def think(self):
        return "Brain is thinking"


class Lungs:
    def __init__(self):
        self.capacity = "6 liters"

    def breathe(self):
        return "Lungs are breathing"


class Stomach:
    def digest(self):
        return "Stomach is digesting food"

class EnergyLevel:
    def __init__(self):
        self.level = 100

class Sleep:
    def sleep(self):
        return "Sleeping to restore energy"
     
class Exercise:
    def exercise(self):
        return "Exercising to burn energy"
    
class ImmuneSystem:
    def fight_infection(self):
        return "Immune system is fighting infection"


class HumanBody:
    def __init__(self, name):
        self.name = name
        self.heart = Heart()
        self.brain = Brain()
        self.lungs = Lungs()
        self.stomach = Stomach()
        self.energy_level = 100
        self.sleep = Sleep()
        self.immune_system = ImmuneSystem()

    def sleep(self):
        self.energy_level += 20
        return f"{self.name} is sleeping"

    def exercise(self):
        self.energy_level -= 15
        return f"{self.name} is exercising"

    def status(self):
        return f"Energy Level: {self.energy_level}"


# Creating a human body object
person = HumanBody("John")

print(person.heart.beat())
print(person.brain.think())
print(person.lungs.breathe())
print(person.stomach.digest())
print(person.exercise())
print(person.status())
print(person.sleep())
print(person.status())






                    
                        



                        

                        


                    
                        

