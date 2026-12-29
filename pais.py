
import math


class Pais:

    INDICADORES_VALIDOS = [
        "Internet",
        "I&D",
        "Indústria"
    ]

    def __init__(self, nome: str, codigo: str):
        self.set_nome(nome)
        self.set_codigo(codigo)

        self.valores_internet = {}
        self.valores_id = {}
        self.valores_industria = {}

    def __str__(self) -> str:
        return (
            f"Pais(nome='{self.nome}', "
            f"codigo='{self.codigo}')"
        )

    # Getters

    def get_nome(self) -> str:
        return self.nome

    def get_codigo(self) -> str:
        return self.codigo

    # Setters

    def set_nome(self, nome: str) -> None:
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError(
                "O nome do país não pode estar vazio."
            )

        self.nome = nome.strip()

    def set_codigo(self, codigo: str) -> None:
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError(
                "O código do país não pode estar vazio."
            )

        self.codigo = codigo.strip().upper()

    # Gestão dos indicadores

    def get_valores(self, indicador: str) -> dict:
        if indicador not in self.INDICADORES_VALIDOS:
            raise ValueError(
                f"Indicador inválido: {indicador}"
            )

        if indicador == "Internet":
            return self.valores_internet

        elif indicador == "I&D":
            return self.valores_id

        elif indicador == "Indústria":
            return self.valores_industria

        raise ValueError(
            f"Indicador inválido: {indicador}"
        )

    def get_valor(self, indicador: str, ano: int):
        if not isinstance(ano, int) or isinstance(ano, bool):
            raise ValueError(
                "O ano deve ser um número inteiro."
            )

        valores = self.get_valores(indicador)

        return valores.get(ano)

    def adicionar_valor(
        self,
        indicador: str,
        ano: int,
        valor: float
    ) -> None:

        if isinstance(valor, bool):
            raise ValueError(
                "O valor deve ser numérico, não booleano."
            )

        if not isinstance(ano, int) or isinstance(ano, bool):
            raise ValueError(
                "O ano deve ser um número inteiro."
            )

        if ano <= 0:
            raise ValueError(
                "O ano deve ser positivo."
            )

        try:
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValueError(
                "O valor deve ser numérico."
            )

        if not math.isfinite(valor):
            raise ValueError(
                "O valor deve ser um número finito."
            )

        valores = self.get_valores(indicador)

        valores[ano] = valor
