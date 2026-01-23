# 📊 Trabalho de Grafos – AEDS03

[![UFOP](https://img.shields.io/badge/Universidade-UFOP-blue)](https://www.ufop.br)  
[![Disciplina](https://img.shields.io/badge/Disciplina-AEDS%20III-green)](https://www.ufop.br)

> Trabalho Prático de **Algoritmos e Estruturas de Dados III (AEDS III)**  
> **Universidade Federal de Ouro Preto (UFOP)**

---

## 📖 Tabela de Conteúdos

- [Sobre o Projeto](#sobre-o-projeto)  
- [Objetivos Acadêmicos](#objetivos-acadêmicos)  
- [Funcionalidades](#funcionalidades)  
- [Fluxo Geral do Sistema](#fluxo-geral-do-sistema)  
- [Tecnologias Utilizadas](#tecnologias-utilizadas)  
- [Como Executar](#como-executar)  
- [Estrutura do Projeto, Considerações Acadêmicas e Autor](#estrutura-do-projeto-considerações-acadêmicas-e-autor)  

---

## 📄 Sobre o Projeto

Este projeto consiste na implementação, em linguagem **Python**, de estruturas e algoritmos fundamentais de **Teoria dos Grafos**, desenvolvidos como parte da disciplina **AEDS03 – Algoritmos e Estruturas de Dados III**.  

O foco principal do trabalho é a **representação eficiente de grafos** e a **aplicação prática de algoritmos clássicos de caminhos mínimos**, permitindo a análise de desempenho e comportamento de cada abordagem conforme o tipo de grafo e suas características (peso, direção e densidade).  

O sistema utiliza **arquivos de entrada em formato texto** para representar grafos e gera **arquivos de saída** com os resultados obtidos pelos algoritmos implementados.

---

## 🎯 Objetivos Acadêmicos

1. **Modelagem de Grafos:** Representação de grafos utilizando **Lista de Adjacências** e **Matriz de Adjacências**  
2. **Leitura Estruturada de Dados:** Construção de grafos a partir de arquivos de texto  
3. **Algoritmos de Caminhos Mínimos:** Implementação e comparação de algoritmos clássicos  
4. **Análise Algorítmica:** Avaliação de complexidade, comportamento e aplicabilidade de cada algoritmo  
5. **Organização Modular:** Separação clara entre leitura, estrutura de dados e algoritmos  

---

## ⚙️ Funcionalidades

O sistema suporta duas formas de representação:  
- **Lista de Adjacências** – eficiente para grafos esparsos e menor consumo de memória  
- **Matriz de Adjacências** – acesso direto às arestas, melhor para grafos densos  

**Algoritmos Implementados:**  
- **Dijkstra:** caminho mínimo a partir de um vértice origem, sem pesos negativos, complexidade \(O(V^2)\)  
- **Bellman-Ford:** permite arestas com peso negativo, detecta ciclos negativos, complexidade \(O(V \cdot E)\)  
- **Floyd-Warshall:** caminho mínimo entre todos os pares de vértices, programação dinâmica, complexidade \(O(V^3)\)  

Arquivos de entrada: `map_*.txt`  
Arquivos de saída: `saida_*.txt`  

---

## 🧠 Fluxo Geral do Sistema

1. Leitura do grafo a partir de arquivo texto  
2. Construção da estrutura de dados (lista ou matriz)  
3. Execução do algoritmo selecionado  
4. Geração do arquivo de saída com os resultados  

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3  
- **Bibliotecas padrão:** `sys`, `math`, `time`  
- Nenhuma biblioteca externa é necessária  

---

## 🚀 Como Executar

git clone https://github.com/Arthurffv/AEDS03-Trabalho-Grafos.git
cd AEDS03-Trabalho-Grafos
python Main.py

AEDS03-Trabalho-Grafos</br>
 ┣ 📜 Ler_Mapa.py</br>
 ┣ 📜 ListaAdjacencias.py</br>
 ┣ 📜 MatrizAdjacencias.py</br>
 ┣ 📜 dijkstra.py</br>
 ┣ 📜 bellmanFord.py</br>
 ┣ 📜 floydWarshall.py</br>
 ┣ 📜 Main.py</br>
 ┣ 📜 map_*.txt</br>
 ┣ 📜 saida_*.txt</br>
 ┗ 📜 README.md</br>

## Considerações Acadêmicas:

Este trabalho evidencia:
Diferenças práticas entre algoritmos de caminhos mínimos
Impacto da representação do grafo no desempenho
Limitações e aplicações reais de cada algoritmo
O projeto foi estruturado para facilitar leitura, manutenção e extensão, permitindo a inclusão de novos algoritmos futuramente.

## 👨‍🎓 Autor

**Arthur Fernando Fernandes Vasconcelos**  
Engenharia de Computação  
Algoritmos e Estruturas de Dados III (AEDS III)  
Universidade Federal de Ouro Preto (UFOP)
