
import lang

from gestor import Gestor


class Main:

    def __init__(self):
        self.gestor = None

    def escolher_idioma(self):
        while True:
            print(lang.t("lang_prompt"))
            print(lang.t("lang_pt"))
            print(lang.t("lang_en"))

            escolha = input(
                lang.t("lang_choice")
            ).strip()

            if escolha == "1":
                lang.set_language("pt")
                return

            elif escolha == "2":
                lang.set_language("en")
                return

            else:
                print(lang.t("lang_invalid"))
                print()

    def mostrar_menu(self):
        print()
        print("=" * 70)
        print(lang.t("menu_title"))
        print("=" * 70)

        for i in range(1, 10):
            print(
                f"{i}. {lang.t(f'menu_{i}')}"
            )

        print(f"0. {lang.t('menu_0')}")
        print("-" * 70)

    def executar_opcao(self, opcao):

        opcoes = {
            "1": self.gestor.carregar_datasets,
            "2": self.gestor.listar_paises,
            "3": self.gestor.consultar_indicadores,
            "4": self.gestor.comparar_paises,
            "5": self.gestor.criar_meta,
            "6": self.gestor.listar_metas,
            "7": self.gestor.editar_meta,
            "8": self.gestor.apagar_meta,
            "9": self.gestor.visualizar_paises_cumprem_meta
        }

        funcao = opcoes.get(opcao)

        if funcao is None:
            print(lang.t("invalid_option"))
            return

        funcao()

    def executar(self):

        self.escolher_idioma()

        # Criar o Gestor depois da escolha do idioma.
        self.gestor = Gestor()

        while True:
            self.mostrar_menu()

            opcao = input(
                lang.t("choose_option")
            ).strip()

            if opcao == "0":
                print(lang.t("bye"))
                break

            self.executar_opcao(opcao)


def main():
    programa = Main()
    programa.executar()


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print()
        print(lang.t("bye"))

    except EOFError:
        print()
        print(lang.t("bye"))
