class SecurePlant:
    def __init__(self, name):
        self.name = name
        self.__height = 0
        self.__age = 0

    def set_height(self, height):
        if height < 0:
            print(
                f"\nInvalid operation attempted: "
                f"height {height}cm [REJECTED]"
            )
            print("Security: Negative height rejected")
        else:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")

    def set_age(self, age):
        if age < 0:
            print(
                f"\nInvalid operation attempted: "
                f"age {age} days [REJECTED]"
            )
            print("Security: Negative age rejected")
        else:
            self.__age = age
            print(f"Age updated: {age} days [OK]")

    def get_height(self):
        return self.__height

    def get_age(self):
        return self.__age


print("=== Garden Security System ===")
plant = SecurePlant("Rose")
print(f"Plant created: {plant.name}")
plant.set_height(25)
plant.set_age(30)
plant.set_height(-5)

print(
    f"\nCurrent plant: {plant.name} "
    f"({plant.get_height()}cm, {plant.get_age()} days)"
)
