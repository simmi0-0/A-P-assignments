class Yourself:
    def __init__(self, name, age, favorite_color, race, height, eye_color):
        self.name = name
        self.age = age
        self.favorite_color = favorite_color
        self.race = race
        self.height = height
        self.eye_color = eye_color

    def show(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old. My favorite color is {self.favorite_color}. I am {self.height} tall. My eye color is {self.eye_color}")
        print("👋😊")

me = Yourself("Simran", 19, "Forest Green", "Asian", "5'0", "Dark Brown")
me.show()