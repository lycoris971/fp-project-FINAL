_current_language = "pt"

TEXTS = {
    "pt": {
        "lang_prompt": "Escolha o idioma / Choose language:",
        "lang_pt": "1. Português",
        "lang_en": "2. English",
        "lang_choice": "Opção / Option: ",
        "lang_invalid": "Opção inválida / Invalid option",
        "multiple_countries": "Foram encontrados vários países:",
        "indicator_header": "Indicador",
        "meta_summary": "Meta: {name} | Indicador: {indicator} | Valor objetivo: {value} | Relação: {relation}",
        "current_meta": "Atual: {meta}",
        "meta_validation_error": "Os dados da meta são inválidos.",
        "save_error": "Erro ao guardar as metas: {error}",
        "csv_empty": "O ficheiro {file} está vazio.",
        "csv_invalid_header": "Cabeçalho inválido em {file}; esperado 'Entity, Code, Year, Value', recebido '{header}'.",
        "csv_missing_years": "O ficheiro {file} não contém colunas de anos.",
        "csv_invalid_year": "Ano inválido na linha {row} do ficheiro {file}: {year}.",
        "csv_duplicate_year": "Ano duplicado no ficheiro {file}: {year}.",
        "csv_column_count": "Número de colunas inválido na linha {row} de {file}: esperado {expected}, recebido {actual}.",
        "csv_empty_country_fields": "Nome da entidade ou código vazio na linha {row} de {file}.",
        "csv_duplicate_code": "Código duplicado {code} no ficheiro {file}.",
        "csv_duplicate_country_year": "Registo duplicado para o código {code} e ano {year} no ficheiro {file}.",
        "csv_no_records": "O ficheiro {file} não contém registos de dados.",
        "csv_invalid_value": "Valor inválido no ficheiro {file}, linha {row}, ano {year}: {value}.",
        "csv_non_finite_value": "Valor não finito no ficheiro {file}, linha {row}, ano {year}: {value}.",
        "csv_read_error": "Erro ao ler o CSV {file}: {error}",
        "csv_country_name_mismatch": "O código {code} está associado a nomes diferentes: '{first_name}' em {first_file} e '{second_name}' em {second_file}.",
        "goals_invalid_structure": "Estrutura inválida em {file}. O ficheiro foi preservado e o salvamento está bloqueado; corrija-o e reinicie a aplicação.",
        "goals_invalid_records": "Foram ignorados {count} registos inválidos ou duplicados em {file}. O original foi preservado e o salvamento está bloqueado; corrija-o e reinicie a aplicação.",
        "goals_json_error": "Não foi possível ler o JSON {file}: {error}. O original foi preservado e o salvamento está bloqueado; corrija-o e reinicie a aplicação.",
        "goals_read_error": "Não foi possível ler {file}: {error}. O salvamento está bloqueado para proteger os dados.",
        "goals_save_blocked": "Salvamento bloqueado para proteger {file}. Corrija o ficheiro e reinicie a aplicação.",
        "year_unavailable": "O ano não está disponível nos dados carregados. Anos disponíveis: {years}.",
        "no_year_data": "Não existem anos disponíveis para os dados selecionados.",

        "menu_title": "Plataforma de Monitorização da Transformação Digital e Industrial",
        "menu_1": "Carregar datasets",
        "menu_2": "Listar países",
        "menu_3": "Consultar indicadores de um país / ano",
        "menu_4": "Comparar indicadores entre países",
        "menu_5": "Criar meta de transformação digital",
        "menu_6": "Listar metas",
        "menu_7": "Editar meta",
        "menu_8": "Apagar meta",
        "menu_9": "Visualizar países que cumprem uma meta selecionada",
        "menu_0": "Sair",
        "choose_option": "Escolha uma opção: ",
        "invalid_option": "Opção inválida. Tente novamente.",

        "loading_data": "A carregar datasets...",
        "loaded_n": "Carregados {n} países.",
        "file_not_found": "Ficheiro não encontrado: {file}",
        "error_reading": "Erro ao ler o ficheiro: {file}",
        "load_first": "Primeiro deve carregar os datasets (opção 1).",

        "countries_title": "Lista de países:",
        "total_countries": "Total: {n} países.",

        "consult_title": "Consultar indicadores de um país / ano",
        "enter_country": "País (nome ou código): ",
        "enter_year": "Ano: ",
        "country_not_found": "País não encontrado.",
        "invalid_year": "Ano inválido.",
        "indicator_internet": "Internet",
        "indicator_rd": "I&D",
        "indicator_industry": "Indústria",
        "unit_population": "% da população",
        "unit_gdp": "% do PIB",

        "compare_title": "Comparar indicadores entre países",
        "compare_country_1": "1.º país (nome ou código): ",
        "compare_country_2": "2.º país (nome ou código): ",

        "create_meta_title": "Criar meta de transformação digital",
        "enter_meta_name": "Nome/código da meta: ",
        "enter_indicator": "Indicador (Internet / I&D / Indústria): ",
        "enter_value": "Valor objetivo: ",
        "enter_relation": "Relação (maior / menor / igual / maior ou igual / menor ou igual): ",
        "meta_created": "Meta criada com sucesso.",
        "meta_exists": "Já existe uma meta com esse nome.",
        "meta_not_found": "Meta não encontrada.",
        "invalid_indicator": "Indicador inválido.",
        "invalid_value": "Valor inválido.",
        "invalid_relation": "Relação inválida.",
        "metas_title": "Lista de metas:",
        "no_metas": "Não existem metas criadas.",
        "edit_meta_title": "Editar meta",
        "edit_success": "Meta editada com sucesso.",
        "leave_blank_keep": "Enter para manter",
        "delete_meta_title": "Apagar meta",
        "delete_success": "Meta apagada com sucesso.",

        "view_meta_title": "Visualizar países que cumprem uma meta",
        "enter_year_optional": "Ano (Enter para todos): ",
        "enter_country_optional": "País (Enter para todos): ",
        "results_found": "Resultados encontrados: {n}",
        "no_results": "Nenhum resultado encontrado.",

        "sem_dados": "sem dados",
        "bye": "A sair...",
        "relation_maior": "maior",
        "relation_menor": "menor",
        "relation_igual": "igual",
        "relation_maior_igual": "maior ou igual",
        "relation_menor_igual": "menor ou igual",
    },
    "en": {
        "lang_prompt": "Escolha o idioma / Choose language:",
        "lang_pt": "1. Português",
        "lang_en": "2. English",
        "lang_choice": "Opção / Option: ",
        "lang_invalid": "Opção inválida / Invalid option",
        "multiple_countries": "Several countries were found:",
        "indicator_header": "Indicator",
        "meta_summary": "Goal: {name} | Indicator: {indicator} | Target value: {value} | Relation: {relation}",
        "current_meta": "Current: {meta}",
        "meta_validation_error": "The goal data is invalid.",
        "save_error": "Error saving the goals: {error}",
        "csv_empty": "File {file} is empty.",
        "csv_invalid_header": "Invalid header in {file}; expected 'Entity, Code, Year, Value', received '{header}'.",
        "csv_missing_years": "File {file} has no year columns.",
        "csv_invalid_year": "Invalid year on row {row} of file {file}: {year}.",
        "csv_duplicate_year": "Duplicate year in file {file}: {year}.",
        "csv_column_count": "Invalid number of columns on row {row} of {file}: expected {expected}, got {actual}.",
        "csv_empty_country_fields": "Entity name or code is empty on row {row} of {file}.",
        "csv_duplicate_code": "Duplicate code {code} in file {file}.",
        "csv_duplicate_country_year": "Duplicate record for code {code} and year {year} in file {file}.",
        "csv_no_records": "File {file} contains no data records.",
        "csv_invalid_value": "Invalid value in file {file}, row {row}, year {year}: {value}.",
        "csv_non_finite_value": "Non-finite value in file {file}, row {row}, year {year}: {value}.",
        "csv_read_error": "Error reading CSV {file}: {error}",
        "csv_country_name_mismatch": "Entity code {code} has conflicting names: '{first_name}' in {first_file} and '{second_name}' in {second_file}.",
        "goals_invalid_structure": "Invalid structure in {file}. The file was preserved and saving is blocked; fix it and restart the application.",
        "goals_invalid_records": "Skipped {count} invalid or duplicate records in {file}. The original was preserved and saving is blocked; fix it and restart the application.",
        "goals_json_error": "Could not read JSON {file}: {error}. The original was preserved and saving is blocked; fix it and restart the application.",
        "goals_read_error": "Could not read {file}: {error}. Saving is blocked to protect the data.",
        "goals_save_blocked": "Saving is blocked to protect {file}. Fix the file and restart the application.",
        "year_unavailable": "That year is not available in the loaded data. Available years: {years}.",
        "no_year_data": "No years are available for the selected data.",

        "menu_title": "Digital and Industrial Transformation Monitoring Platform",
        "menu_1": "Load datasets",
        "menu_2": "List countries",
        "menu_3": "Consult indicators of a country / year",
        "menu_4": "Compare indicators between countries",
        "menu_5": "Create digital transformation goal",
        "menu_6": "List goals",
        "menu_7": "Edit goal",
        "menu_8": "Delete goal",
        "menu_9": "View countries that meet a selected goal",
        "menu_0": "Exit",
        "choose_option": "Choose an option: ",
        "invalid_option": "Invalid option. Try again.",

        "loading_data": "Loading datasets...",
        "loaded_n": "Loaded {n} countries.",
        "file_not_found": "File not found: {file}",
        "error_reading": "Error reading file: {file}",
        "load_first": "You must load datasets first (option 1).",

        "countries_title": "List of countries:",
        "total_countries": "Total: {n} countries.",

        "consult_title": "Consult indicators of a country / year",
        "enter_country": "Country (name or code): ",
        "enter_year": "Year: ",
        "country_not_found": "Country not found.",
        "invalid_year": "Invalid year.",
        "indicator_internet": "Internet",
        "indicator_rd": "R&D",
        "indicator_industry": "Industry",
        "unit_population": "% of population",
        "unit_gdp": "% of GDP",

        "compare_title": "Compare indicators between countries",
        "compare_country_1": "1st country (name or code): ",
        "compare_country_2": "2nd country (name or code): ",

        "create_meta_title": "Create digital transformation goal",
        "enter_meta_name": "Goal name/code: ",
        "enter_indicator": "Indicator (Internet / R&D / Industry): ",
        "enter_value": "Target value: ",
        "enter_relation": "Relation (greater / less / equal / greater or equal / less or equal): ",
        "meta_created": "Goal created successfully.",
        "meta_exists": "A goal with that name already exists.",
        "meta_not_found": "Goal not found.",
        "invalid_indicator": "Invalid indicator.",
        "invalid_value": "Invalid value.",
        "invalid_relation": "Invalid relation.",
        "metas_title": "List of goals:",
        "no_metas": "No goals created.",
        "edit_meta_title": "Edit goal",
        "edit_success": "Goal edited successfully.",
        "leave_blank_keep": "Enter to keep",
        "delete_meta_title": "Delete goal",
        "delete_success": "Goal deleted successfully.",

        "view_meta_title": "View countries that meet a goal",
        "enter_year_optional": "Year (Enter for all): ",
        "enter_country_optional": "Country (Enter for all): ",
        "results_found": "Results found: {n}",
        "no_results": "No results found.",

        "sem_dados": "no data",
        "bye": "Exiting...",
        "relation_maior": "greater",
        "relation_menor": "less",
        "relation_igual": "equal",
        "relation_maior_igual": "greater or equal",
        "relation_menor_igual": "less or equal",
    },
}


def set_language(lang):
    global _current_language
    if lang in TEXTS:
        _current_language = lang


def get_language():
    return _current_language


def t(key, **kwargs):
    text = TEXTS.get(_current_language, {}).get(key)
    if text is None:
        return f"[{key}]"
    if kwargs:
        return text.format(**kwargs)
    return text


if __name__ == "__main__":
    print(t("lang_prompt"))
    print(t("lang_pt"))
    print(t("lang_en"))
    escolha = input(t("lang_choice")).strip()
    if escolha == "1":
        set_language("pt")
    elif escolha == "2":
        set_language("en")
    else:
        print(t("lang_invalid"))
    print("---")
    print(t("menu_title"))
    print(t("menu_1"))
    print(t("menu_0"))
