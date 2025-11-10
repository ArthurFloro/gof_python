class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Au au!"

class Cat(Animal):
    def speak(self):
        return "Miau"

class AnimalFactory:
    @staticmethod
    def criar(tipo):
        if tipo == "cachorro":
            return Dog()
        elif tipo == "gato":
            return Cat()
        else:
            raise ValueError("Tipo desconhecido")

# Exemplo de uso
animal = AnimalFactory.criar("cachorro")
print(animal.speak())
