
import math


class Meta:

    RELATIONS_VALIDAS = [
        "maior",
        "menor",
        "igual",
        "maior ou igual",
        "menor ou igual"
    ]

    INDICADORES_VALIDOS = [
        "Internet",
        "I&D",
        "Indústria"
    ]

    def __init__(
        self,
        nome,
        indicador,
        valor_objetivo,
        relacao
    ):
        self.set_nome(nome)
        self.set_indicador(indicador)
        self.set_valor_objetivo(valor_objetivo)
        self.set_relacao(relacao)

    def __str__(self):
        return (
            f"Meta(nome='{self.nome}', "
            f"indicador='{self.indicador}', "
            f"valor_objetivo={self.valor_objetivo}, "
            f"relacao='{self.relacao}')"
        )

    # Getters

    def get_nome(self):
        return self.nome

    def get_indicador(self):
        return self.indicador

    def get_valor_objetivo(self):
        return self.valor_objetivo

    def get_relacao(self):
        return self.relacao

    # Setters com validação

    def set_nome(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError(
                "O nome da meta não pode estar vazio."
            )

        self.nome = nome.strip()

    def set_indicador(self, indicador):
        if indicador not in self.INDICADORES_VALIDOS:
            raise ValueError(
                f"Indicador inválido: {indicador}"
            )

        self.indicador = indicador

    def set_valor_objetivo(self, valor):
        if isinstance(valor, bool):
            raise ValueError(
                "O valor objetivo deve ser numérico, não booleano."
            )

        try:
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValueError(
                "O valor objetivo deve ser numérico."
            )

        if not math.isfinite(valor):
            raise ValueError(
                "O valor objetivo deve ser um número finito."
            )

        self.valor_objetivo = valor

    def set_relacao(self, relacao):
        if relacao not in self.RELATIONS_VALIDAS:
            raise ValueError(
                f"Relação inválida: {relacao}"
            )

        self.relacao = relacao

    # Verificação da meta

    def verifica(self, valor):
        if valor is None or isinstance(valor, bool):
            return False

        try:
            valor = float(valor)
        except (TypeError, ValueError):
            return False

        if not math.isfinite(valor):
            return False

        if self.relacao == "maior":
            return valor > self.valor_objetivo

        elif self.relacao == "menor":
            return valor < self.valor_objetivo

        elif self.relacao == "igual":
            return valor == self.valor_objetivo

        elif self.relacao == "maior ou igual":
            return valor >= self.valor_objetivo

        elif self.relacao == "menor ou igual":
            return valor <= self.valor_objetivo

        return False

    # Conversão para JSON

    def to_dict(self):
        return {
            "nome": self.nome,
            "indicador": self.indicador,
            "valor_objetivo": self.valor_objetivo,
            "relacao": self.relacao
        }

    @classmethod
    def from_dict(cls, dados):
        if not isinstance(dados, dict):
            raise ValueError(
                "Os dados da meta devem estar num dicionário."
            )

        return cls(
            dados["nome"],
            dados["indicador"],
            dados["valor_objetivo"],
            dados["relacao"]
        )
