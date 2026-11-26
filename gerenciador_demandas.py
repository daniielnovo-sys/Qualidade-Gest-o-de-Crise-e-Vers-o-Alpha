
# TECHFLOW CORE - GERENCIADOR DE DEMANDAS

from utils import (
    exibir_cabecalho,
    ler_texto,
    ler_inteiro,
    ler_valor,
    validar_prioridade,
    formatar_cep
)

from integracoes_api import consultar_dolar


demandas = []

STATUS_VALIDOS = [
    "Aberta",
    "Em andamento",
    "Concluída"
]


def converter_para_dolar(valor_brl, cotacao):
    """Converte reais para dólares usando a cotação atual."""

    if cotacao is None or cotacao <= 0:
        return None

    return round(valor_brl / cotacao, 2)


def cadastrar_demanda():
    """Cadastra uma nova demanda no sistema."""

    exibir_cabecalho("CADASTRAR DEMANDA")

    identificador = ler_inteiro("ID: ")

    if identificador is None:
        return

    if identificador <= 0:
        print("O ID deve ser positivo.")
        return

    if any(d["id"] == identificador for d in demandas):
        print("Esse ID já está cadastrado.")
        return

    titulo = ler_texto("Título: ")
    if titulo is None:
        return

    solicitante = ler_texto("Solicitante: ")
    if solicitante is None:
        return

    prioridade = ler_texto(
        "Prioridade (Baixa, Média, Alta, Crítica): "
    )

    if prioridade is None:
        return

    prioridade = prioridade.capitalize()

    if not validar_prioridade(prioridade):
        print("Prioridade inválida.")
        return

    cep_digitado = ler_texto("CEP: ")

    if cep_digitado is None:
        return

    cep = formatar_cep(cep_digitado)

    if cep is None:
        print("CEP inválido. Informe oito números.")
        return

    cidade = ler_texto("Cidade: ")

    if cidade is None:
        return

    valor_brl = ler_valor("Valor estimado em reais: R$ ")

    if valor_brl is None:
        return

    print("\nConsultando cotação do dólar...")

    cotacao = consultar_dolar()
    valor_usd = converter_para_dolar(valor_brl, cotacao)

    nova_demanda = {
        "id": identificador,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "status": "Aberta",
        "valor_estimado_brl": valor_brl,
        "valor_estimado_usd": valor_usd
    }

    demandas.append(nova_demanda)

    print("\nDemanda cadastrada com sucesso!")
    print(f"Valor em reais: R$ {valor_brl:.2f}")

    if valor_usd is not None:
        print(f"Valor em dólar: US$ {valor_usd:.2f}")
    else:
        print("Conversão indisponível.")


def listar_demandas():
    """Lista todas as demandas cadastradas."""

    exibir_cabecalho("LISTA DE DEMANDAS")

    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return

    for demanda in demandas:
        print("-" * 40)

        for campo, valor in demanda.items():

            if campo == "valor_estimado_brl":
                print(f"Valor estimado: R$ {valor:.2f}")

            elif campo == "valor_estimado_usd":
                if valor is not None:
                    print(f"Valor em dólar: US$ {valor:.2f}")
                else:
                    print("Valor em dólar: Indisponível")

            else:
                print(f"{campo.capitalize()}: {valor}")

    print("-" * 40)


def buscar_demanda():
    """Busca uma demanda pelo ID."""

    exibir_cabecalho("BUSCAR DEMANDA")

    identificador = ler_inteiro("ID da demanda: ")

    if identificador is None:
        return

    for demanda in demandas:

        if demanda["id"] == identificador:

            print("\nDemanda encontrada:")
            print("-" * 40)

            for campo, valor in demanda.items():

                if campo == "valor_estimado_brl":
                    print(f"Valor estimado: R$ {valor:.2f}")

                elif campo == "valor_estimado_usd":
                    if valor is not None:
                        print(f"Valor em dólar: US$ {valor:.2f}")
                    else:
                        print("Valor em dólar: Indisponível")

                else:
                    print(f"{campo.capitalize()}: {valor}")

            return

    print("Demanda não encontrada.")


def filtrar_por_prioridade():
    """Lista somente demandas de uma prioridade escolhida."""

    exibir_cabecalho("FILTRAR POR PRIORIDADE")

    prioridade = ler_texto(
        "Prioridade desejada (Baixa, Média, Alta, Crítica): "
    )

    if prioridade is None:
        return

    prioridade = prioridade.capitalize()

    if not validar_prioridade(prioridade):
        print("Prioridade inválida.")
        return

    encontradas = [
        demanda for demanda in demandas
        if demanda["prioridade"].casefold()
        == prioridade.casefold()
    ]

    if not encontradas:
        print("Nenhuma demanda encontrada nessa prioridade.")
        return

    for demanda in encontradas:
        print("-" * 40)
        print(f"ID: {demanda['id']}")
        print(f"Título: {demanda['titulo']}")
        print(f"Prioridade: {demanda['prioridade']}")
        print(f"Status: {demanda['status']}")


def atualizar_status():
    """Atualiza o status de uma demanda."""

    exibir_cabecalho("ATUALIZAR STATUS")

    identificador = ler_inteiro("ID da demanda: ")

    if identificador is None:
        return

    for demanda in demandas:

        if demanda["id"] == identificador:

            print("\nStatus disponíveis:")

            for status in STATUS_VALIDOS:
                print(status)

            novo_status = ler_texto("Novo status: ")

            if novo_status is None:
                return

            novo_status = novo_status.capitalize()

            if novo_status not in STATUS_VALIDOS:
                print("Status inválido.")
                return

            demanda["status"] = novo_status

            print("Status atualizado com sucesso!")
            return

    print("Demanda não encontrada.")


def excluir_demanda():
    """Exclui uma demanda pelo ID."""

    exibir_cabecalho("EXCLUIR DEMANDA")

    identificador = ler_inteiro("ID da demanda: ")

    if identificador is None:
        return

    for demanda in demandas:

        if demanda["id"] == identificador:

            demandas.remove(demanda)

            print("Demanda excluída com sucesso!")
            return

    print("Demanda não encontrada.")


def menu():
    """Exibe o menu principal do TechFlow Core."""

    while True:

        exibir_cabecalho("TECHFLOW CORE")

        print("1 - Cadastrar demanda")
        print("2 - Listar demandas")
        print("3 - Buscar demanda")
        print("4 - Atualizar status")
        print("5 - Excluir demanda")
        print("6 - Filtrar por prioridade")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_demanda()

        elif opcao == "2":
            listar_demandas()

        elif opcao == "3":
            buscar_demanda()

        elif opcao == "4":
            atualizar_status()

        elif opcao == "5":
            excluir_demanda()

        elif opcao == "6":
            filtrar_por_prioridade()

        elif opcao == "0":
            print("Sistema encerrado!")
            break

        else:
            print("Opção inválida!")

        input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    menu()
