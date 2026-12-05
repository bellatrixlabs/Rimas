# importa as bibliotecas necessárias
import time
import requests
from bs4 import BeautifulSoup
from rich.console import Console
from rich.rule import Rule
from loguru import logger
from rich import print


# Guarda um site que contém rimas para requisição HTTP
site_principal = "https://pt.azrhymes.com/"
site = "https://pt.azrhymes.com/?q="


# função de checar se o acesso ao site foi permitido


def checar_status_servidor():
    resultado = requests.get(site_principal)
    if resultado.status_code == 200:
        console.print("[green]Acesso concedido.[/green]\n")
        time.sleep(1)
        print("\033c", end="")
    else:
        console.print("[red]Acesso negado.[/red]\n")


# inicializa o console Rich
console = Console()


# checa status

checar_status_servidor()


# imprime o nome do script
def info_app():
    print("📚 Rimas\n")
    print("Encontre rimas para qualquer palavra.\n")


info_app()
# Cria um loop principal que volta a pedir uma palavra ao usuário
buscando = True
while buscando:
    # imprime o menu
    print("1. Pesquisar rimas")
    print("2. Sair\n")

    opcao = input(">>> ")
    print("\n")

    if opcao == "1":
        print("\033c", end="")
        # pede uma palavra ao usuário
        while True:
            rima1 = input("Digite uma palavra: ")
            print("\n")

            # sai da pesquisa de rimas caso digite 'q'

            if rima1 == "q":
                print("\033c", end="")
                console.print("Voltando...\n")
                time.sleep(1)
                print("\033c", end="")
                info_app()
                break

            # faz uma requisição HTTP ao site

            resultado = requests.get(site + rima1)
            soup = BeautifulSoup(resultado.text, "html.parser")

            if resultado.status_code == 200:
                # imprime uma mensagem de busca de rimas
                console.print(f"Buscando rimas para [yellow]'{rima1}'[/yellow].\n")

                time.sleep(1)
                print("\033c", end="")

                # mostra todas as rimas que foram encontradas

                print("Rimas encontradas:\n")
                for rimas in soup.find_all("span", class_="result"):
                    numero_rimas = soup.find("span", class_="n-results")
                    if rimas:
                        print(f"•{rimas.text}")

                    # imprime um aviso caso nao encontre rimas
                    else:
                        console.print("[red]Nenhuma rima encontrada.[/red]\n")
                        time.sleep(1)

            # imprime o numero de rimas que foram encontradas
            print("\n")

            print(f"Total de rimas: {numero_rimas.text}.\n")
            console.print("Dica:  digite 'q' para voltar.\n")

            print("\n")

    # encerra o programa caso solicitado
    elif opcao == "2":
        print("\033c", end="")
        break
