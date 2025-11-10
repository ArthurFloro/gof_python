class Logger:
    _instancia = None  # Armazena a única instância
    
    def __new__(cls):
        # Verifica se a instância única ainda não foi criada
        if cls._instancia is None:
            # Cria a nova instância
            cls._instancia = super().__new__(cls)
            # Adiciona a lista de mensagens (só na primeira vez)
            cls._instancia.mensagens = []
        
        # Retorna a instância única (nova ou existente)
        return cls._instancia

    def log(self, mensagem):
        """Adiciona uma mensagem à lista de logs."""
        self.mensagens.append(mensagem)

    def mostrar_logs(self):
        """Exibe todas as mensagens logadas."""
        print("--- LOGS ---")
        for msg in self.mensagens:
            print(msg)
        print("------------")


# --- Testando o Singleton Logger ---

# 1. Obtendo a instância do logger (será criada aqui)
logger_app = Logger()

# 2. Logando mensagens
logger_app.log("Aplicação iniciada.")
logger_app.log("Módulo A carregado.")

# 3. Obtendo a "outra" instância do logger em outra parte do código
#    (na verdade, é a mesma instância)
logger_modulo_b = Logger()

# 4. Verificando se são a mesma instância
print(f"logger_app é o mesmo objeto que logger_modulo_b? {logger_app is logger_modulo_b}") # True

# 5. Logando a partir da "outra" instância
logger_modulo_b.log("Módulo B carregado.")

# 6. Exibindo os logs (todos aparecerão)
#    Mesmo chamando a partir do 'logger_app', vemos a mensagem do 'logger_modulo_b'
logger_app.mostrar_logs()