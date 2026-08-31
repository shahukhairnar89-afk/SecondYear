class SimpleConstructor:
    def __init__(self, name):  #Constructor
        self.name = name

    def __init__(self):  #Constructor-2
        pass
    def show_name(self):
        print("Name:", self.name)

    def __del__(self):
        print("Simple Constructor object is being deleted")

    def run(self):
        pass

if __name__ == "__main__":
    obj = SimpleConstructor()
    obj.run()