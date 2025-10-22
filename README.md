 Gerenciamento de Frota de Veículos

Este projeto em Python representa um sistema básico de gerenciamento de veículos, utilizando princípios de programação orientada a objetos (POO). Ele inclui uma classe base Veiculo e subclasses especializadas como CarroPasseio e Caminhao.

 Estrutura do Projeto

- Veiculo: Classe base com atributos e métodos comuns a qualquer veículo.
- CarroPasseio: Subclasse que herda de Veiculo e adiciona atributos e comportamentos específicos de carros de passeio.
- Caminhao: Subclasse que herda de Veiculo e adiciona atributos e comportamentos específicos de caminhões.

 Classes e Funcionalidades
 Classe Veiculo

Atributos:
- marca (str)
- modelo (str)
- ano_fabricacao (int)
- chassi (str)
- cor (str)
- quilometragem (float)

Métodos:
- registrar_manutencao(tipo, custo): Registra o tipo e custo de uma manutenção.
- exibir_informacoes(detalhado): Exibe os atributos básicos ou todos os detalhes do veículo.