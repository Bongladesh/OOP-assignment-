# Base class
class Animal:
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
    
    def move(self):
        raise NotImplementedError("Subclasses must implement move() method!")
    
    def speak(self):
        raise NotImplementedError("Subclasses must implement speak() method!")

# Derived classes with polymorphism
class Bird(Animal):
    def move(self):
        return f"{self.name} is flying through the {self.habitat}! 🕊️"
    
    def speak(self):
        return "Chirp chirp! 🎵"

class Fish(Animal):
    def move(self):
        return f"{self.name} is swimming in the {self.habitat}! 🐠"
    
    def speak(self):
        return "Blub blub! 💧"

class Mammal(Animal):
    def move(self):
        return f"{self.name} is running across the {self.habitat}! 🐾"
    
    def speak(self):
        return "Growl! 🗣️"

class Snake(Animal):
    def move(self):
        return f"{self.name} is slithering through the {self.habitat}! 🐍"
    
    def speak(self):
        return "Hiss! 🐍"

# Function demonstrating polymorphism
def animal_showcase(animals):
    print("🐾 ANIMAL MOVEMENT SHOWCASE 🐾")
    print("=" * 40)
    for animal in animals:
        print(animal.move())
        print(animal.speak())
        print("-" * 40)

# Example usage
if __name__ == "__main__":
    # Create different animals
    animals = [
        Bird("Eagle", "mountains"),
        Fish("Clownfish", "ocean"),
        Mammal("Lion", "savannah"),
        Snake("Python", "jungle")
    ]
    
    # Demonstrate polymorphism
    animal_showcase(animals)
    
    # Individual examples
    eagle = Bird("Eagle", "sky")
    print(f"\nIndividual example: {eagle.move()}")