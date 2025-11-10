class Veiculo:
    def mover(self):
        pass

class Carro(Veiculo):
    def mover(self):
        return "Tirando onda no civic"

class Moto(Veiculo):
    def mover(self):
        return "Dando grau de moto"
    
class Bicicleta(Veiculo):
    def mover(self):
        return "Andando de bike"

class AnimalFactory:
    @staticmethod
    def criar(tipo):
        if tipo == "carro":
            return Carro()
        elif tipo == "moto":
            return Moto()
        elif tipo == "bicicleta":
            return Bicicleta()
        else:
            raise ValueError("Tipo desconhecido")

# Exemplo de uso
tipodeveiculo = input("Qual veiculo você deseja utilizar ? (carro, moto ou bicicleta)\n")
veiculo = AnimalFactory.criar(tipodeveiculo)
print(veiculo.mover())
