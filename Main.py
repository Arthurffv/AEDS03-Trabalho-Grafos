from Ler_Mapa import Ler_Mapa

# somente um main para testar se o Ler_Mapa funciona
# Lembre-se de colocar o nome do arquivo entre aspas!
def main():
    nome_do_arquivo = "map_10x10.txt"

    resultado = Ler_Mapa(nome_do_arquivo)

    if resultado is not None:
        grafo, inicio, fim, linhas, colunas, mapa = resultado

        print("\n" + "="*40)
        print("       RESULTADO DA LEITURA")
        print("="*40)
        print(f"Dimensões do Mapa: {linhas} linhas x {colunas} colunas")
        print(f"Total de Vértices: {grafo.ordem()}")
        print(f"Total de Arestas : {grafo.tamanho()}")
        print(f"ID do Início (I) : {inicio}")
        print(f"ID do Fim (F)    : {fim}")

        print("-" * 40)
        print(f"TESTE: Vizinhos do vértice INÍCIO ({inicio}):")
        if inicio != -1:
            vizinhos = grafo.vizinhos(inicio)
            for v, peso in vizinhos:
                l_viz = v // colunas
                c_viz = v % colunas
                terreno = mapa[l_viz][c_viz]
                print(
                    f"  -> Vizinho ID {v} ({l_viz},{c_viz}) "
                    f"[Terreno '{terreno}'] com Custo {peso}"
                )
        else:
            print("ERRO: Início não encontrado no mapa!")

        print("="*40)
        print("Leitura concluída com sucesso! O grafo está pronto.")

if __name__ == "__main__":
    main()
