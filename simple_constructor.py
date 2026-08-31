class SimpleConstructor:

    def __init__(self, name): #Constructor
        self.name = name

    def show_name(self):
        print("Name: ", self.name)


if __name__ == "__main__":
    object = SimpleConstructor("Samyak")
    object.show_name()