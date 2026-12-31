import json
import math
import os
import tempfile

from meta import Meta
from gestorDados import ErroDadosCSV, GestorDados
import lang


class Gestor:
    def __init__(self):
        self.lista_paises = []
        self.lista_metas = []
        self._metas_load_error = False

        base = os.path.dirname(os.path.abspath(__file__))
        self.metas_path = os.path.abspath(
            os.path.join(base, "..", "data", "metas.json")
        )

        self._carregar_metas()

    # ==========================================================
    # GESTÃO DAS METAS
    # ==========================================================

    def _carregar_metas(self):
        self._metas_load_error = False
        if not os.path.exists(self.metas_path):
            self.lista_metas = []
            return

        try:
            with open(self.metas_path, "r", encoding="utf-8") as f:
                dados = json.load(f)

            if not isinstance(dados, list):
                self.lista_metas = []
                self._metas_load_error = True
                print(lang.t("goals_invalid_structure", file=self.metas_path))
                return

            self.lista_metas = []
            nomes_vistos = set()
            registos_invalidos = 0

            for dados_meta in dados:
                try:
                    meta = Meta.from_dict(dados_meta)
                    nome_normalizado = meta.get_nome().casefold()
                    if nome_normalizado in nomes_vistos:
                        registos_invalidos += 1
                        continue
                    nomes_vistos.add(nome_normalizado)
                    self.lista_metas.append(meta)
                except (KeyError, TypeError, ValueError):
                    registos_invalidos += 1

            if registos_invalidos:
                self._metas_load_error = True
                print(
                    lang.t(
                        "goals_invalid_records",
                        count=registos_invalidos,
                        file=self.metas_path
                    )
                )

        except json.JSONDecodeError as e:
            self.lista_metas = []
            self._metas_load_error = True
            print(
                lang.t(
                    "goals_json_error",
                    file=self.metas_path,
                    error=e
                )
            )
        except OSError as e:
            self.lista_metas = []
            self._metas_load_error = True
            print(
                lang.t(
                    "goals_read_error",
                    file=self.metas_path,
                    error=e
                )
            )

    def _guardar_metas(self):
        if self._metas_load_error:
            print(lang.t("goals_save_blocked", file=self.metas_path))
            return False

        dados = [meta.to_dict() for meta in self.lista_metas]

        caminho_temporario = None
        try:
            pasta = os.path.dirname(self.metas_path)

            if pasta:
                os.makedirs(pasta, exist_ok=True)

            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                newline="",
                dir=pasta or ".",
                prefix="metas_",
                suffix=".tmp",
                delete=False
            ) as f:
                caminho_temporario = f.name
                json.dump(
                    dados,
                    f,
                    ensure_ascii=False,
                    indent=2
                )
                f.flush()
                os.fsync(f.fileno())

            os.replace(caminho_temporario, self.metas_path)
            caminho_temporario = None

            return True

        except OSError as e:
            print(lang.t("save_error", error=e))
            return False
        finally:
            if caminho_temporario and os.path.exists(caminho_temporario):
                try:
                    os.remove(caminho_temporario)
                except OSError:
                    pass

    # ==========================================================
    # FUNÇÕES AUXILIARES
    # ==========================================================

    def _normalizar_indicador(self, texto):
        if texto is None:
            return None

        t = texto.strip().lower()

        if t == "internet":
            return "Internet"

        if t in (
            "i&d",
            "id",
            "r&d",
            "rd",
            "investigacao",
            "investigação"
        ):
            return "I&D"

        if t in (
            "industria",
            "indústria",
            "industry"
        ):
            return "Indústria"

        return None

    def _normalizar_relacao(self, texto):
        if texto is None:
            return None

        t = texto.strip().lower()

        if t in (
            "maior",
            "greater",
            ">"
        ):
            return "maior"

        if t in (
            "menor",
            "less",
            "<"
        ):
            return "menor"

        if t in (
            "igual",
            "equal",
            "=",
            "=="
        ):
            return "igual"

        if t in (
            "maior ou igual",
            "maior igual",
            "greater or equal",
            "greater or equal to",
            "greater than or equal",
            "greater than or equal to",
            ">="
        ):
            return "maior ou igual"

        if t in (
            "menor ou igual",
            "menor igual",
            "less or equal",
            "less or equal to",
            "less than or equal",
            "less than or equal to",
            "<="
        ):
            return "menor ou igual"

        return None

    def _encontrar_pais(self, texto):
        if texto is None:
            return None

        t = texto.strip().lower()

        if not t:
            return None

        for pais in self.lista_paises:
            if pais.get_codigo().casefold() == t.casefold():
                return pais

            if pais.get_nome().casefold() == t.casefold():
                return pais

        parciais = [
            pais
            for pais in self.lista_paises
            if t.casefold() in pais.get_nome().casefold()
        ]

        if len(parciais) == 1:
            return parciais[0]

        if len(parciais) > 1:
            print()
            print(lang.t("multiple_countries"))

            for pais in parciais:
                print(
                    f"  - {pais.get_nome()} ({pais.get_codigo()})"
                )

        return None

    def _encontrar_meta(self, nome):
        if nome is None:
            return None

        t = nome.strip().casefold()

        if not t:
            return None

        for meta in self.lista_metas:
            if meta.get_nome().casefold() == t:
                return meta

        return None

    def _formatar_meta(self, meta):
        indicador_chaves = {
            "Internet": "indicator_internet",
            "I&D": "indicator_rd",
            "Indústria": "indicator_industry"
        }
        relacao_chaves = {
            "maior": "relation_maior",
            "menor": "relation_menor",
            "igual": "relation_igual",
            "maior ou igual": "relation_maior_igual",
            "menor ou igual": "relation_menor_igual"
        }
        return lang.t(
            "meta_summary",
            name=meta.get_nome(),
            indicator=lang.t(
                indicador_chaves[meta.get_indicador()]
            ),
            value=meta.get_valor_objetivo(),
            relation=lang.t(
                relacao_chaves[meta.get_relacao()]
            )
        )

    def _pedir_pais(self, chave_prompt):
        while True:
            texto = input(
                lang.t(chave_prompt)
            ).strip()

            if not texto:
                return None

            pais = self._encontrar_pais(texto)

            if pais is not None:
                return pais

            print(
                lang.t("country_not_found")
            )

    def _anos_disponiveis(self, paises=None, indicador=None):
        paises = self.lista_paises if paises is None else paises
        anos = set()

        for pais in paises:
            indicadores = (
                [pais.get_valores(indicador)]
                if indicador is not None
                else [
                    pais.get_valores(nome)
                    for nome in pais.INDICADORES_VALIDOS
                ]
            )
            for valores in indicadores:
                anos.update(valores.keys())

        return sorted(anos)

    def _pedir_ano(
        self,
        chave_prompt,
        opcional=False,
        paises=None,
        indicador=None
    ):
        anos_disponiveis = self._anos_disponiveis(
            paises=paises,
            indicador=indicador
        )

        if not anos_disponiveis and not opcional:
            print(lang.t("no_year_data"))
            return None

        while True:
            texto = input(
                lang.t(chave_prompt)
            ).strip()

            if not texto:
                if opcional:
                    return None

                print(
                    lang.t("invalid_year")
                )
                continue

            try:
                ano = int(texto)

            except ValueError:
                print(
                    lang.t("invalid_year")
                )
                continue

            if ano not in anos_disponiveis:
                print(
                    lang.t(
                        "year_unavailable",
                        years=", ".join(map(str, anos_disponiveis))
                    )
                )
                continue

            return ano

    def _pedir_float(self, chave_prompt):
        while True:
            texto = input(
                lang.t(chave_prompt)
            ).strip()

            if not texto:
                return None

            try:
                valor = float(texto.replace(",", "."))

                if not math.isfinite(valor):
                    raise ValueError

                return valor

            except ValueError:
                print(
                    lang.t("invalid_value")
                )

    def _pedir_indicador(self):
        while True:
            texto = input(
                lang.t("enter_indicator")
            ).strip()

            if not texto:
                return None

            indicador = self._normalizar_indicador(
                texto
            )

            if indicador is not None:
                return indicador

            print(
                lang.t("invalid_indicator")
            )

    def _pedir_relacao(self):
        while True:
            texto = input(
                lang.t("enter_relation")
            ).strip()

            if not texto:
                return None

            relacao = self._normalizar_relacao(
                texto
            )

            if relacao is not None:
                return relacao

            print(
                lang.t("invalid_relation")
            )

    def _fmt_valor(self, valor, unidade):
        if valor is None:
            return lang.t("sem_dados")

        return f"{valor} {unidade}"

    def _verificar_dados(self):
        if not self.lista_paises:
            print(
                lang.t("load_first")
            )
            return False

        return True

    # ==========================================================
    # RF1 - CARREGAR DATASETS
    # ==========================================================

    def carregar_datasets(self):
        print(
            lang.t("loading_data")
        )

        try:
            gd = GestorDados()
            self.lista_paises = gd.carregar_tudo()

        except FileNotFoundError as e:
            print(
                lang.t(
                    "file_not_found",
                    file=str(e)
                )
            )
            return

        except ErroDadosCSV as e:
            print(
                lang.t(
                    "error_reading",
                    file=str(e)
                )
            )
            return

        except (OSError, UnicodeError) as e:
            print(
                lang.t(
                    "error_reading",
                    file=str(e)
                )
            )
            return

        print(
            lang.t(
                "loaded_n",
                n=len(self.lista_paises)
            )
        )

    # ==========================================================
    # RF2 - LISTAR PAÍSES
    # ==========================================================

    def listar_paises(self):
        if not self._verificar_dados():
            return

        print(
            lang.t("countries_title")
        )

        paises_ordenados = sorted(
            self.lista_paises,
            key=lambda pais: pais.get_nome().casefold()
        )

        for i, pais in enumerate(
            paises_ordenados,
            start=1
        ):
            print(
                f"{i:3}. "
                f"{pais.get_nome()} "
                f"({pais.get_codigo()})"
            )

        print(
            lang.t(
                "total_countries",
                n=len(self.lista_paises)
            )
        )

    # ==========================================================
    # RF3 - CONSULTAR INDICADORES
    # ==========================================================

    def consultar_indicadores(self):
        if not self._verificar_dados():
            return

        print(
            f"\n{lang.t('consult_title')}"
        )

        pais = self._pedir_pais(
            "enter_country"
        )

        if pais is None:
            return

        ano = self._pedir_ano(
            "enter_year",
            paises=[pais]
        )

        if ano is None:
            return

        print()
        print(
            f"{pais.get_nome()} "
            f"({pais.get_codigo()}) - {ano}"
        )
        print("-" * 50)

        self._imprimir_indicadores(
            pais,
            ano
        )

    def _imprimir_indicadores(self, pais, ano):
        valor_internet = pais.get_valor(
            "Internet",
            ano
        )

        valor_id = pais.get_valor(
            "I&D",
            ano
        )

        valor_industria = pais.get_valor(
            "Indústria",
            ano
        )

        texto_internet = self._fmt_valor(
            valor_internet,
            lang.t("unit_population")
        )

        texto_id = self._fmt_valor(
            valor_id,
            lang.t("unit_gdp")
        )

        texto_industria = self._fmt_valor(
            valor_industria,
            lang.t("unit_gdp")
        )

        print(
            f"{lang.t('indicator_internet'):<15}"
            f"{texto_internet}"
        )

        print(
            f"{lang.t('indicator_rd'):<15}"
            f"{texto_id}"
        )

        print(
            f"{lang.t('indicator_industry'):<15}"
            f"{texto_industria}"
        )

    # ==========================================================
    # RF4 - COMPARAR PAÍSES
    # ==========================================================

    def comparar_paises(self):
        if not self._verificar_dados():
            return

        print(
            f"\n{lang.t('compare_title')}"
        )

        pais1 = self._pedir_pais(
            "compare_country_1"
        )

        if pais1 is None:
            return

        pais2 = self._pedir_pais(
            "compare_country_2"
        )

        if pais2 is None:
            return

        ano = self._pedir_ano(
            "enter_year",
            paises=[pais1, pais2]
        )

        if ano is None:
            return

        print()
        print(
            f"{lang.t('compare_title')} - {ano}"
        )

        coluna = 22

        print(
            f"{lang.t('indicator_header'):<{coluna}}"
                f"{pais1.get_nome():<{coluna}}"
                f"{pais2.get_nome():<{coluna}}"
        )

        indicadores = [
            (
                "indicator_internet",
                "Internet",
                "unit_population"
            ),
            (
                "indicator_rd",
                "I&D",
                "unit_gdp"
            ),
            (
                "indicator_industry",
                "Indústria",
                "unit_gdp"
            )
        ]

        for chave_rotulo, indicador, chave_unidade in indicadores:

            valor1 = self._fmt_valor(
                pais1.get_valor(
                    indicador,
                    ano
                ),
                lang.t(chave_unidade)
            )

            valor2 = self._fmt_valor(
                pais2.get_valor(
                    indicador,
                    ano
                ),
                lang.t(chave_unidade)
            )

            print(
                f"{lang.t(chave_rotulo):<{coluna}}"
                f"{valor1:<{coluna}}"
                f"{valor2:<{coluna}}"
            )

    # ==========================================================
    # RF5 - CRIAR META
    # ==========================================================

    def criar_meta(self):
        print(
            f"\n{lang.t('create_meta_title')}"
        )

        nome = input(
            lang.t("enter_meta_name")
        ).strip()

        if not nome:
            return

        if self._encontrar_meta(nome) is not None:
            print(
                lang.t("meta_exists")
            )
            return

        indicador = self._pedir_indicador()

        if indicador is None:
            return

        valor = self._pedir_float(
            "enter_value"
        )

        if valor is None:
            return

        relacao = self._pedir_relacao()

        if relacao is None:
            return

        try:
            nova_meta = Meta(
                nome,
                indicador,
                valor,
                relacao
            )

        except ValueError as e:
            print(lang.t("meta_validation_error"))
            return

        self.lista_metas.append(
            nova_meta
        )

        if self._guardar_metas():
            print(
                lang.t("meta_created")
            )
        else:
            self.lista_metas.remove(
                nova_meta
            )

    # ==========================================================
    # RF6 - LISTAR METAS
    # ==========================================================

    def listar_metas(self):
        print(
            f"\n{lang.t('metas_title')}"
        )

        if not self.lista_metas:
            print(
                lang.t("no_metas")
            )
            return

        for i, meta in enumerate(
            self.lista_metas,
            start=1
        ):
            print(
                f"{i}. {self._formatar_meta(meta)}"
            )

    # ==========================================================
    # RF7 - EDITAR META
    # ==========================================================

    def editar_meta(self):
        print(
            f"\n{lang.t('edit_meta_title')}"
        )

        if not self.lista_metas:
            print(
                lang.t("no_metas")
            )
            return

        nome = input(
            lang.t("enter_meta_name")
        ).strip()

        if not nome:
            return

        meta = self._encontrar_meta(nome)

        if meta is None:
            print(
                lang.t("meta_not_found")
            )
            return

        print(
            lang.t("current_meta", meta=self._formatar_meta(meta))
        )

        hint = (
            f" ({lang.t('leave_blank_keep')})"
        )

        novos = {}

        novo_nome = input(
            lang.t("enter_meta_name") + hint
        ).strip()

        if novo_nome:
            if (
                novo_nome.casefold()
                != meta.get_nome().casefold()
                and self._encontrar_meta(novo_nome)
                is not None
            ):
                print(
                    lang.t("meta_exists")
                )
                return

            novos["nome"] = novo_nome

        novo_indicador = input(
            lang.t("enter_indicator") + hint
        ).strip()

        if novo_indicador:
            indicador = self._normalizar_indicador(
                novo_indicador
            )

            if indicador is None:
                print(
                    lang.t("invalid_indicator")
                )
                return

            novos["indicador"] = indicador

        novo_valor = input(
            lang.t("enter_value") + hint
        ).strip()

        if novo_valor:
            try:
                valor = float(novo_valor.replace(",", "."))

                if not math.isfinite(valor):
                    raise ValueError

                novos["valor_objetivo"] = valor

            except ValueError:
                print(
                    lang.t("invalid_value")
                )
                return

        nova_relacao = input(
            lang.t("enter_relation") + hint
        ).strip()

        if nova_relacao:
            relacao = self._normalizar_relacao(
                nova_relacao
            )

            if relacao is None:
                print(
                    lang.t("invalid_relation")
                )
                return

            novos["relacao"] = relacao

        if not novos:
            return

        valores_antigos = {
            "nome": meta.get_nome(),
            "indicador": meta.get_indicador(),
            "valor_objetivo": meta.get_valor_objetivo(),
            "relacao": meta.get_relacao()
        }

        setters = {
            "nome": meta.set_nome,
            "indicador": meta.set_indicador,
            "valor_objetivo": meta.set_valor_objetivo,
            "relacao": meta.set_relacao
        }

        try:
            for chave, valor in novos.items():
                setters[chave](valor)

        except ValueError as e:
            # Repor os valores originais caso alguma validação falhe.
            for chave, valor in valores_antigos.items():
                setters[chave](valor)

            print(lang.t("meta_validation_error"))
            return

        if self._guardar_metas():
            print(
                lang.t("edit_success")
            )

        else:
            # Repor os valores originais se não for possível guardar.
            for chave, valor in valores_antigos.items():
                setters[chave](valor)

    # ==========================================================
    # RF8 - APAGAR META
    # ==========================================================

    def apagar_meta(self):
        print(
            f"\n{lang.t('delete_meta_title')}"
        )

        if not self.lista_metas:
            print(
                lang.t("no_metas")
            )
            return

        nome = input(
            lang.t("enter_meta_name")
        ).strip()

        if not nome:
            return

        meta = self._encontrar_meta(nome)

        if meta is None:
            print(
                lang.t("meta_not_found")
            )
            return

        indice = self.lista_metas.index(
            meta
        )

        self.lista_metas.remove(
            meta
        )

        if self._guardar_metas():
            print(
                lang.t("delete_success")
            )

            self.listar_metas()

        else:
            self.lista_metas.insert(
                indice,
                meta
            )

    # ==========================================================
    # RF9 - VISUALIZAR PAÍSES QUE CUMPREM META
    # ==========================================================

    def visualizar_paises_cumprem_meta(self):
        if not self._verificar_dados():
            return

        print(
            f"\n{lang.t('view_meta_title')}"
        )

        if not self.lista_metas:
            print(
                lang.t("no_metas")
            )
            return

        self.listar_metas()

        nome = input(
            lang.t("enter_meta_name")
        ).strip()

        if not nome:
            return

        meta = self._encontrar_meta(nome)

        if meta is None:
            print(
                lang.t("meta_not_found")
            )
            return

        ano = self._pedir_ano(
            "enter_year_optional",
            opcional=True,
            indicador=meta.get_indicador()
        )

        pais_texto = input(
            lang.t("enter_country_optional")
        ).strip()

        pais_filtro = None

        if pais_texto:
            pais_filtro = self._encontrar_pais(
                pais_texto
            )

            if pais_filtro is None:
                print(
                    lang.t("country_not_found")
                )
                return

        print()
        print(self._formatar_meta(meta))
        print("-" * 60)

        resultados = []

        paises_ordenados = sorted(
            self.lista_paises,
            key=lambda pais: pais.get_nome().casefold()
        )

        for pais in paises_ordenados:

            if (
                pais_filtro is not None
                and pais.get_codigo() != pais_filtro.get_codigo()
            ):
                continue

            valores = pais.get_valores(
                meta.get_indicador()
            )

            for ano_atual in sorted(
                valores.keys()
            ):

                if (
                    ano is not None
                    and ano_atual != ano
                ):
                    continue

                valor = valores[ano_atual]

                if meta.verifica(valor):
                    resultados.append(
                        (
                            pais,
                            ano_atual,
                            valor
                        )
                    )

        if not resultados:
            print(
                lang.t("no_results")
            )
            return

        print(
            lang.t(
                "results_found",
                n=len(resultados)
            )
        )

        for pais, ano_resultado, valor in resultados:
            print(
                f"  {pais.get_nome()} "
                f"({pais.get_codigo()}) - "
                f"{ano_resultado}: "
                f"{valor}"
            )
