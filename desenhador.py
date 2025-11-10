# 1. O Memento (Lembrança)
# Agora ele guarda o estado de 'x' e 'y'
class Memento:
    def __init__(self, x, y):
        # O 'estado' salvo são as coordenadas
        self.x = x
        self.y = y

# 2. O Originator (O objeto que tem o estado)
# Renomeamos Editor para Desenhador
class Desenhador:
    def __init__(self, x=0, y=0):
        # O estado inicial do desenhador é a posição (x, y)
        self.x = x
        self.y = y

    def mover(self, novo_x, novo_y):
        # Este método 'muda o estado' do desenhador
        print(f"Movendo para: ({novo_x}, {novo_y})")
        self.x = novo_x
        self.y = novo_y

    def salvar(self):
        # Cria um Memento com o estado ATUAL (x e y atuais)
        print("--- Posição salva! ---")
        return Memento(self.x, self.y)

    def restaurar(self, memento):
        # Restaura o estado (x e y) a partir do Memento
        print("--- Restaurando posição... ---")
        self.x = memento.x
        self.y = memento.y

    def mostrar_posicao(self):
        # Apenas um método auxiliar para vermos a posição
        return f"Posição atual: ({self.x}, {self.y})"

# --- Exemplo de uso ---

# O 'desenhador' começa em (0, 0)
desenhador = Desenhador()
print(desenhador.mostrar_posicao())

# Movemos para um ponto
desenhador.mover(100, 50)

# Salvamos essa posição (100, 50)
ponto_salvo = desenhador.salvar()
print(desenhador.mostrar_posicao())

# Movemos para um novo local
desenhador.mover(-20, 300)
print(desenhador.mostrar_posicao()) # Mostra (-20, 300)

# Agora, restauramos o ponto que salvamos
desenhador.restaurar(ponto_salvo)
print(desenhador.mostrar_posicao()) # Mostra (100, 50) de novo