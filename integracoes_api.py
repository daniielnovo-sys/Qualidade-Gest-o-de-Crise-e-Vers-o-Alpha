
import urllib.request
import urllib.error
import json


def fazer_requisicao(url):
    """Realiza uma requisição HTTP e trata possíveis erros."""

    try:
        requisicao = urllib.request.Request(
            url,
            headers={"User-Agent": "TechFlowCore/1.0"}
        )

        with urllib.request.urlopen(requisicao, timeout=10) as resposta:
            conteudo = resposta.read().decode("utf-8")
            return json.loads(conteudo)

    except urllib.error.HTTPError as erro:
        print(f"Erro HTTP: {erro.code}")
        return None

    except urllib.error.URLError:
        print("Erro: verifique sua conexão com a internet.")
        return None

    except (TimeoutError, OSError):
        print("Erro: conexão indisponível ou tempo esgotado.")
        return None

    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Erro: resposta inválida da API.")
        return None


def consultar_cep(cep):
    """Consulta um endereço utilizando a API ViaCEP."""

    cep = "".join(
        caractere for caractere in cep
        if caractere.isdigit()
    )

    if len(cep) != 8:
        print("CEP inválido. Informe oito números.")
        return None

    url = f"https://viacep.com.br/ws/{cep}/json/"
    dados = fazer_requisicao(url)

    if dados and not dados.get("erro"):
        return dados

    print("CEP não encontrado.")
    return None


def consultar_dolar():
    """Consulta a cotação atual do dólar em reais."""

    url = (
        "https://economia.awesomeapi.com.br/"
        "json/last/USD-BRL"
    )

    dados = fazer_requisicao(url)

    try:
        if dados and "USDBRL" in dados:
            return float(dados["USDBRL"]["bid"])

    except (ValueError, KeyError, TypeError):
        print("Erro ao interpretar a cotação.")

    return None
