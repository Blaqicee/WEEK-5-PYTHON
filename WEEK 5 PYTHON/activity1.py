# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class with encapsulation
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Inheritance (calling parent constructor)
        self.storage = storage
        self.__battery = battery  # Encapsulation: private attribute

    def charge(self, amount):
        """Increase battery but max at 100"""
        self.__battery = min(100, self.__battery + amount)
        print(f"🔋 Battery charged to {self.__battery}%")

    def use(self, hours):
        """Reduce battery based on usage"""
        drain = hours * 10
        self.__battery = max(0, self.__battery - drain)
        print(f"📱 Used for {hours} hrs. Battery now at {self.__battery}%")

    def get_battery(self):
        """Safe way to check battery level"""
        return self.__battery


# --- Example usage ---
phone1 = Smartphone("Samsung", "Galaxy S25", "256GB", 80)
print("Phone:", phone1.device_info())
phone1.use(3)
phone1.charge(15)
print("Battery Check:", phone1.get_battery())
