# Plataforma de Monitorização da Transformação Digital e Industrial

Este projeto foi desenvolvido para a unidade curricular de **Fundamentos de Programação**, no âmbito da licenciatura em **Matemática Aplicada e Tecnologias Digitais**, no ISCTE.

A ideia é reunir três indicadores num só programa de consola e permitir consultar os dados de vários países ao longo dos anos. Para além da consulta e comparação dos indicadores, a aplicação permite definir metas e verificar que países as cumprem.

## O que é possível fazer

Depois de carregar os ficheiros, o menu permite:

- consultar a lista de países disponíveis;
- ver os indicadores de um país num determinado ano;
- comparar dois países no mesmo ano;
- criar, consultar, alterar e apagar metas;
- procurar os países que cumprem uma meta, podendo limitar a pesquisa a um ano ou a um país.

A aplicação pode ser utilizada em **português ou inglês**. As metas criadas ficam guardadas em `data/metas.json`, por isso continuam disponíveis quando o programa é iniciado novamente.

## Indicadores e ficheiros de dados

São utilizados os três ficheiros CSV disponibilizados para o projeto:

| Ficheiro | Indicador |
| --- | --- |
| `internet.csv` | População que utiliza a Internet (% da população) |
| `investigacao.csv` | Despesa em investigação e desenvolvimento (% do PIB) |
| `industria.csv` | Valor acrescentado da indústria transformadora (% do PIB) |

Os ficheiros seguem a estrutura original dos dados: `Entity`, `Code`, `Year` e a coluna com o valor do indicador. Como o nome da última coluna muda de ficheiro para ficheiro, o programa identifica os campos comuns e lê a última coluna como valor.

Os três ficheiros são cruzados pelo código da entidade e pelo ano. Quando não existe um valor para determinado indicador, esse dado fica assinalado como indisponível; não é substituído por zero. Assim, um valor em falta não é confundido com um valor real igual a `0`.

Os dados têm origem em [Our World in Data](https://ourworldindata.org/), conforme indicado no enunciado do projeto.

## Como executar

É necessário ter **Python 3** instalado. O projeto utiliza apenas módulos da biblioteca padrão do Python, por isso não é preciso instalar pacotes adicionais.

1. Descarregar ou clonar o repositório.
2. Abrir o terminal na pasta principal `plataforma-monitorizacao-digital`.
3. Executar:

```bash
python src/main.py
```

No Windows, também pode ser necessário utilizar:

```bash
py src/main.py
```

Quando o programa abrir, escolher o idioma e selecionar a opção **1 — Carregar datasets**. Depois disso, as restantes opções do menu ficam disponíveis.

> Os ficheiros CSV devem permanecer na pasta `data`. A aplicação procura os dados nessa localização, independentemente da pasta a partir da qual o comando é executado.

## Organização dos ficheiros

```text
plataforma-monitorizacao-digital/
│
├── data/
│   ├── internet.csv
│   ├── investigacao.csv
│   ├── industria.csv
│   └── metas.json
│
├── src/
│   ├── main.py
│   ├── pais.py
│   ├── meta.py
│   ├── gestor.py
│   ├── gestorDados.py
│   └── lang.py
│
└── README.md
```

De forma resumida, `main.py` controla o menu e o fluxo da aplicação, `gestor.py` reúne as operações principais, `gestorDados.py` trata da leitura dos CSV e `pais.py` e `meta.py` representam os respetivos objetos. O ficheiro `lang.py` contém os textos apresentados nos dois idiomas.

## Nota sobre os dados guardados

O ficheiro `data/metas.json` é utilizado para guardar as metas criadas durante a utilização do programa. Pode começar vazio (`[]`); à medida que forem criadas metas, a aplicação atualiza o ficheiro. Convém não o apagar se se pretender manter as metas já guardadas.
