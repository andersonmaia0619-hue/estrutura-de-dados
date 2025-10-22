from Veiculo import Veiculo

class Caminhao(Veiculo):
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem, capacidade_toneladas, eixos):
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.capacidade_toneladas = capacidade_toneladas
        self.eixos = eixos
        self.vistorias = []  

    def registrar_vistoria(self, motivo, multa=0):
        self.vistorias.append({'motivo': motivo, 'multa': multa})
        print(f"Vistoria registrada: {motivo}. Multa: R${multa:.2f}")

    def exibir_informacoes(self, detalhado=False):
        super().exibir_informacoes(detalhado)
        if detalhado:
            print(f"Capacidade (toneladas): {self.capacidade_toneladas:.1f}")
            print(f"Número de Eixos: {self.eixos}")