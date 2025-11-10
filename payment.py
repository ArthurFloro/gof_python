class Pagamento:
    def pagar(self):
        pass

class Pix(Pagamento):
    def pagar(self):
        return "Pagamento pix processado"

class Cartão(Pagamento):
    def pagar(self):
        return "Pagamento cartão processado"
    
class Boleto(Pagamento):
    def pagar(self):
        return "Pagamento boleto processado"

class PaymentFactory:
    @staticmethod
    def criar(tipo):
        if tipo == "pix":
            return Pix()
        elif tipo == "cartão":
            return Cartão()
        elif tipo == "boleto":
            return Boleto()
        else:
            raise ValueError("Tipo desconhecido")

# Exemplo de uso

tipodepagamento = input("Qual a forma de pagamento ? (1 - Pix), (2- Cartão), (3 - Boleto)")
pagamento = PaymentFactory.criar(tipodepagamento)
print(pagamento.pagar())
