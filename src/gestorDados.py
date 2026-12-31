
import csv
import math
import os

from pais import Pais
import lang


class ErroDadosCSV(ValueError):
    """Erro esperado na leitura ou validação dos datasets CSV."""


class GestorDados:

    def __init__(self, data_dir=None):
        if data_dir is None:
            base = os.path.dirname(os.path.abspath(__file__))
            self.data_dir = os.path.abspath(
                os.path.join(base, "..", "data")
            )
        else:
            self.data_dir = os.path.abspath(data_dir)

    def _ler_ficheiro(self, nome_ficheiro):
        """Lê um dataset OWID no formato Entity, Code, Year, Value.

        O nome da quarta coluna varia consoante o indicador, por isso o
        leitor valida as três primeiras colunas e trata a quarta como valor.
        Os valores vazios representam dados em falta e não são convertidos
        para zero.
        """
        caminho = os.path.join(self.data_dir, nome_ficheiro)

        if not os.path.isfile(caminho):
            raise FileNotFoundError(caminho)

        resultado = {}

        try:
            with open(
                caminho,
                "r",
                encoding="utf-8-sig",
                newline=""
            ) as ficheiro:
                reader = csv.reader(ficheiro)

                try:
                    header = next(reader)
                except StopIteration:
                    raise ErroDadosCSV(
                        lang.t("csv_empty", file=nome_ficheiro)
                    )

                cabecalho_recebido = tuple(
                    coluna.strip().casefold()
                    for coluna in header[:3]
                )

                if (
                    len(header) != 4
                    or cabecalho_recebido != ("entity", "code", "year")
                    or not header[3].strip()
                ):
                    raise ErroDadosCSV(
                        lang.t(
                            "csv_invalid_header",
                            file=nome_ficheiro,
                            header=", ".join(header)
                        )
                    )

                for numero_linha, linha in enumerate(reader, start=2):
                    if not linha or all(not celula.strip() for celula in linha):
                        continue

                    if len(linha) != 4:
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_column_count",
                                file=nome_ficheiro,
                                row=numero_linha,
                                expected=4,
                                actual=len(linha)
                            )
                        )

                    nome = linha[0].strip()
                    codigo = linha[1].strip().upper()
                    texto_ano = linha[2].strip()
                    texto_valor = linha[3].strip()

                    if not nome or not codigo:
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_empty_country_fields",
                                file=nome_ficheiro,
                                row=numero_linha
                            )
                        )

                    try:
                        ano = int(texto_ano)
                    except ValueError:
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_invalid_year",
                                file=nome_ficheiro,
                                row=numero_linha,
                                year=texto_ano
                            )
                        )

                    if ano <= 0:
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_invalid_year",
                                file=nome_ficheiro,
                                row=numero_linha,
                                year=texto_ano
                            )
                        )

                    registo = resultado.get(codigo)
                    if registo is None:
                        registo = {
                            "nome": nome,
                            "valores": {}
                        }
                        resultado[codigo] = registo
                    elif registo["nome"].casefold() != nome.casefold():
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_country_name_mismatch",
                                code=codigo,
                                first_name=registo["nome"],
                                first_file=nome_ficheiro,
                                second_name=nome,
                                second_file=nome_ficheiro
                            )
                        )

                    if ano in registo["valores"]:
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_duplicate_country_year",
                                file=nome_ficheiro,
                                code=codigo,
                                year=ano
                            )
                        )

                    # Uma célula vazia significa ausência de observação.
                    # Não se deve confundir ausência de dados com 0.0.
                    if not texto_valor:
                        continue

                    try:
                        valor = float(texto_valor)
                    except ValueError:
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_invalid_value",
                                file=nome_ficheiro,
                                row=numero_linha,
                                year=ano,
                                value=texto_valor
                            )
                        )

                    if not math.isfinite(valor):
                        raise ErroDadosCSV(
                            lang.t(
                                "csv_non_finite_value",
                                file=nome_ficheiro,
                                row=numero_linha,
                                year=ano,
                                value=texto_valor
                            )
                        )

                    registo["valores"][ano] = valor

        except csv.Error as e:
            raise ErroDadosCSV(
                lang.t(
                    "csv_read_error",
                    file=nome_ficheiro,
                    error=e
                )
            ) from e

        if not resultado:
            raise ErroDadosCSV(
                lang.t("csv_no_records", file=nome_ficheiro)
            )

        return resultado

    def carregar_internet(self):
        return self._ler_ficheiro("internet.csv")

    def carregar_investigacao(self):
        return self._ler_ficheiro("investigacao.csv")

    def carregar_industria(self):
        return self._ler_ficheiro("industria.csv")

    def carregar_tudo(self):

        dados_internet = self.carregar_internet()
        dados_id = self.carregar_investigacao()
        dados_industria = self.carregar_industria()

        todos_codigos = set()

        todos_codigos.update(dados_internet.keys())
        todos_codigos.update(dados_id.keys())
        todos_codigos.update(dados_industria.keys())

        nomes_por_codigo = {}
        for nome_ficheiro, dados in (
            ("internet.csv", dados_internet),
            ("investigacao.csv", dados_id),
            ("industria.csv", dados_industria)
        ):
            for codigo, registo in dados.items():
                nome = registo["nome"]
                anterior = nomes_por_codigo.get(codigo)
                if anterior and anterior["nome"].casefold() != nome.casefold():
                    raise ErroDadosCSV(
                        lang.t(
                            "csv_country_name_mismatch",
                            code=codigo,
                            first_name=anterior["nome"],
                            first_file=anterior["file"],
                            second_name=nome,
                            second_file=nome_ficheiro
                        )
                    )
                if anterior is None:
                    nomes_por_codigo[codigo] = {
                        "nome": nome,
                        "file": nome_ficheiro
                    }

        lista_paises = []

        for codigo in sorted(todos_codigos):

            nome = None

            if codigo in dados_internet:
                nome = dados_internet[codigo]["nome"]

            elif codigo in dados_id:
                nome = dados_id[codigo]["nome"]

            elif codigo in dados_industria:
                nome = dados_industria[codigo]["nome"]

            if nome is None:
                continue

            pais = Pais(nome, codigo)

            if codigo in dados_internet:
                pais.valores_internet = (
                    dados_internet[codigo]["valores"]
                )

            if codigo in dados_id:
                pais.valores_id = (
                    dados_id[codigo]["valores"]
                )

            if codigo in dados_industria:
                pais.valores_industria = (
                    dados_industria[codigo]["valores"]
                )

            lista_paises.append(pais)

        return lista_paises
