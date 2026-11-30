"""
Sistema de Controle de Despesas Pessoais
Projeto Integrador - Laboratorio de Programacao
Linguagem: Python 3
Armazenamento: JSON

O programa demonstra:
- cadastro e listagem de despesas;
- busca linear e busca binaria por descricao;
- Bubble Sort para ordenar por valor;
- Selection Sort para ordenar por descricao;
- persistencia dos dados em arquivo JSON.
"""

import json
import os
from datetime import datetime

ARQUIVO_DADOS = "despesas.json"


def carregar_despesas():
    """Carrega as despesas do JSON. Retorna lista vazia se o arquivo nao existir."""
    if not os.path.exists(ARQUIVO_DADOS):
        return []
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        if isinstance(dados, list):
            return dados
        return []
    except (json.JSONDecodeError, OSError):
        print("Aviso: nao foi possivel ler o arquivo. Uma lista vazia sera utilizada.")
        return []


def salvar_despesas(despesas):
    """Salva a lista de despesas em formato JSON."""
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(despesas, arquivo, ensure_ascii=False, indent=4)


def proximo_id(despesas):
    """Gera um identificador inteiro simples e unico para a lista atual."""
    if not despesas:
        return 1
    return max(item["id"] for item in despesas) + 1


def cadastrar_despesa(despesas):
    descricao = input("Descricao: ").strip()
    if not descricao:
        print("A descricao nao pode ficar vazia.")
        return

    categoria = input("Categoria (ex.: alimentacao, transporte): ").strip()
    if not categoria:
        categoria = "Nao informada"

    while True:
        valor_texto = input("Valor (ex.: 35.90): ").strip().replace(",", ".")
        try:
            valor = float(valor_texto)
            if valor <= 0:
                print("Informe um valor maior que zero.")
                continue
            break
        except ValueError:
            print("Valor invalido. Digite um numero, por exemplo 35.90.")

    data_texto = input("Data (DD/MM/AAAA) ou Enter para hoje: ").strip()
    if not data_texto:
        data = datetime.now().strftime("%d/%m/%Y")
    else:
        try:
            datetime.strptime(data_texto, "%d/%m/%Y")
            data = data_texto
        except ValueError:
            print("Data invalida. Sera utilizada a data de hoje.")
            data = datetime.now().strftime("%d/%m/%Y")

    despesa = {
        "id": proximo_id(despesas),
        "descricao": descricao,
        "categoria": categoria,
        "valor": round(valor, 2),
        "data": data
    }
    despesas.append(despesa)
    salvar_despesas(despesas)
    print("Despesa cadastrada com sucesso.")


def listar_despesas(despesas):
    if not despesas:
        print("Nenhuma despesa cadastrada.")
        return
    print("\nID | DATA       | DESCRICAO                 | CATEGORIA       | VALOR")
    print("-" * 78)
    for item in despesas:
        print(
            f'{item["id"]:>2} | {item["data"]:<10} | '
            f'{item["descricao"][:25]:<25} | '
            f'{item["categoria"][:15]:<15} | R$ {item["valor"]:>8.2f}'
        )


def busca_linear(despesas, descricao):
    """Busca sequencial: verifica os registros um a um."""
    alvo = descricao.strip().casefold()
    for indice, item in enumerate(despesas):
        if item["descricao"].casefold() == alvo:
            return indice
    return -1


def busca_binaria_por_descricao(despesas, descricao):
    """
    Busca binaria por descricao.
    PRE-CONDIÇÃO: a lista deve estar ordenada alfabeticamente por descricao.
    """
    alvo = descricao.strip().casefold()
    inicio = 0
    fim = len(despesas) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        atual = despesas[meio]["descricao"].casefold()

        if atual == alvo:
            return meio
        if atual < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1


def selection_sort_por_descricao(despesas):
    """Ordena uma copia da lista por descricao usando Selection Sort."""
    resultado = despesas.copy()
    n = len(resultado)
    for i in range(n):
        menor = i
        for j in range(i + 1, n):
            if resultado[j]["descricao"].casefold() < resultado[menor]["descricao"].casefold():
                menor = j
        resultado[i], resultado[menor] = resultado[menor], resultado[i]
    return resultado


def bubble_sort_por_valor(despesas):
    """Ordena uma copia da lista por valor crescente usando Bubble Sort."""
    resultado = despesas.copy()
    n = len(resultado)
    for i in range(n):
        houve_troca = False
        for j in range(0, n - i - 1):
            if resultado[j]["valor"] > resultado[j + 1]["valor"]:
                resultado[j], resultado[j + 1] = resultado[j + 1], resultado[j]
                houve_troca = True
        if not houve_troca:
            break
    return resultado


def pesquisar_despesa(despesas):
    if not despesas:
        print("Cadastre despesas antes de pesquisar.")
        return
    termo = input("Digite a descricao exata que deseja localizar: ").strip()
    ordenadas = selection_sort_por_descricao(despesas)
    indice = busca_binaria_por_descricao(ordenadas, termo)
    if indice == -1:
        print("Despesa nao encontrada.")
    else:
        item = ordenadas[indice]
        print(
            f'Encontrada: ID {item["id"]} | {item["descricao"]} | '
            f'{item["categoria"]} | R$ {item["valor"]:.2f} | {item["data"]}'
        )


def mostrar_total(despesas):
    total = sum(item["valor"] for item in despesas)
    print(f"Quantidade de despesas: {len(despesas)}")
    print(f"Total registrado: R$ {total:.2f}")


def menu():
    despesas = carregar_despesas()
    while True:
        print("\n===== CONTROLE DE DESPESAS PESSOAIS =====")
        print("1 - Cadastrar despesa")
        print("2 - Listar despesas")
        print("3 - Pesquisar por descricao (busca binaria)")
        print("4 - Ordenar por valor (Bubble Sort)")
        print("5 - Ordenar por descricao (Selection Sort)")
        print("6 - Exibir total")
        print("0 - Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            cadastrar_despesa(despesas)
        elif opcao == "2":
            listar_despesas(despesas)
        elif opcao == "3":
            pesquisar_despesa(despesas)
        elif opcao == "4":
            ordenadas = bubble_sort_por_valor(despesas)
            print("\nDespesas ordenadas por valor crescente:")
            listar_despesas(ordenadas)
        elif opcao == "5":
            ordenadas = selection_sort_por_descricao(despesas)
            print("\nDespesas ordenadas alfabeticamente:")
            listar_despesas(ordenadas)
        elif opcao == "6":
            mostrar_total(despesas)
        elif opcao == "0":
            salvar_despesas(despesas)
            print("Dados salvos. Programa encerrado.")
            break
        else:
            print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    menu()
