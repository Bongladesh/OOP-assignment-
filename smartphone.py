class Smartphone:
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery_life = battery_life  # in hours
        self.is_on = False
        self.apps_installed = []
    
    def power_on(self):
        if not self.is_on:
            self.is_on = True
            return f"{self.brand} {self.model} is now powered on! 📱"
        return "Phone is already on!"
    
    def power_off(self):
        if self.is_on:
            self.is_on = False
            return "Phone is now powered off!"
        return "Phone is already off!"
    
    def install_app(self, app_name):
        if self.is_on:
            self.apps_installed.append(app_name)
            return f"Installed {app_name} successfully!"
        return "Cannot install app - phone is off!"
    
    def check_storage(self):
        used_storage = len(self.apps_installed) * 0.5  # assuming 0.5GB per app
        available = self.storage - used_storage
        return f"Storage: {used_storage}GB used, {available}GB available"
    
    def __str__(self):
        return f"{self.brand} {self.model} | {self.storage}GB | {self.battery_life}h battery"

# Inheritance Example: GamingSmartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery_life, gpu, cooling_system):
        super().__init__(brand, model, storage, battery_life)
        self.gpu = gpu
        self.cooling_system = cooling_system
        self.gaming_mode = False
    
    def enable_gaming_mode(self):
        self.gaming_mode = True
        return "Gaming mode activated! 🎮"
    
    def disable_gaming_mode(self):
        self.gaming_mode = False
        return "Gaming mode deactivated!"
    
    def install_game(self, game_name):
        if self.gaming_mode:
            return f"Installing {game_name} with optimized settings!"
        return "Please enable gaming mode first for optimal installation!"

# Example usage
if __name__ == "__main__":
    # Create regular smartphone
    phone1 = Smartphone("Samsung", "Galaxy S23", 256, 24)
    print(phone1)
    print(phone1.power_on())
    print(phone1.install_app("WhatsApp"))
    
    # Create gaming smartphone
    gaming_phone = GamingSmartphone("ASUS", "ROG Phone", 512, 18, "Adreno 730", "Vapor Chamber")
    print(gaming_phone)
    print(gaming_phone.enable_gaming_mode())
    print(gaming_phone.install_game("Genshin Impact"))