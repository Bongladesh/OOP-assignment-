# Python Object-Oriented Programming Assignment

## 📁 Project Overview
This repository contains solutions for two Python OOP assignments demonstrating key object-oriented programming concepts including classes, inheritance, polymorphism, and encapsulation.

## 📂 Files Included
- `smartphone.py` - Assignment 1: Smartphone class with inheritance
- `animals.py` - Assignment 2: Polymorphism challenge with animals
- `README.txt` - This documentation file

## 🎯 Assignment 1: Smartphone Class Design
### Features Implemented
- **Base Class**: `Smartphone` with attributes (brand, model, storage, battery life)
- **Methods**: power_on(), power_off(), install_app(), check_storage()
- **Inheritance**: `GamingSmartphone` subclass with additional features
- **Encapsulation**: Private attributes with public methods for access

### Key Concepts Demonstrated
- Constructor initialization with unique values
- Method overloading and class inheritance
- Real-world object modeling

## 🎯 Assignment 2: Polymorphism Challenge
### Features Implemented
- **Base Class**: `Animal` with abstract methods move() and speak()
- **Derived Classes**: `Bird`, `Fish`, `Mammal`, `Snake` with polymorphic behavior
- **Polymorphic Function**: `animal_showcase()` demonstrating runtime polymorphism

### Key Concepts Demonstrated
- Method overriding in subclasses
- Polymorphic behavior through inheritance
- Abstract base class implementation

## 🚀 How to Run the Code

### Option 1: Run Individual Files
```bash
# Run smartphone example
python smartphone.py
Option 2: Import and Use Classes
python
from smartphone import Smartphone, GamingSmartphone
from animals import Bird, Fish, Mammal, Snake

# Create and use objects
my_phone = Smartphone("Apple", "iPhone 15", 128, 20)
eagle = Bird("Eagle", "mountains")
🛠️ Technical Requirements
Python 3.6 or higher

No external dependencies required

Standard Python library only

📊 Example Output
Smartphone Program Output:
text
Samsung Galaxy S23 | 256GB | 24h battery
Samsung Galaxy S23 is now powered on! 📱
Installed WhatsApp successfully!
Animals Program Output:
text
🐾 ANIMAL MOVEMENT SHOWCASE 🐾
========================================
Eagle is flying through the mountains! 🕊️
Chirp chirp! 🎵
----------------------------------------
Clownfish is swimming in the ocean! 🐠
Blub blub! 💧
----------------------------------------

# Run animals polymorphism example
python animals.py
