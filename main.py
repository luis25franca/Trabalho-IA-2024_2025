from graph import Graph
from node import Node
from state import State

def main():
    g = Graph()
    s = State()
    s.create_state()

    exit = -1
    while exit != 0:
        s.get_vehicle_states()
        
        print("1-Imprimir Grafo")
        print("2-Desenhar Grafo")
        print("3-Imprimir  nodos de Grafo")
        print("4-Imprimir arestas de Grafo")
        print("5-DFS")
        print("6-BFS")
        print("7-A*")
        print("8-Greedy")
        print("9-Mudar Clima")
        print("0-Sair")
        
        exit = int(input("Introduza a sua opcão -> "))
        
        if exit == 1:
            s.update_state()
        '''    
        if exit == 0:
            print("Saindo...")
        elif exit == 1:
            print(g.graph)
            l = input("prima enter para continuar")
        elif exit == 2:
            g.draw()
        elif exit == 3:
            print(g.graph.keys())
            l = input("prima enter para continuar")
        elif exit == 4:
            print(g.imprime_aresta())
            l = input("prima enter para continuar")
        elif exit == 5:
            inicio = input("Nodo inicial -> ")
            fim = input("Nodo final -> ")
            print(s.dfs(inicio, fim, path=[], visited=set()))
            l = input("prima enter para continuar")
        elif exit == 6:
            inicio = input("Nodo inicial -> ")
            fim = input("Nodo final -> ")
            print(g.procura_BFS(inicio, fim))
            l = input("prima enter para continuar")
        elif exit == 7:
            inicio = input("Nodo inicial -> ")
            fim = input("Nodo final -> ")
            print(g.procura_aStar(inicio, fim))
            l = input("prima enter para continuar")
        elif exit == 8:
            inicio = input("Nodo inicial -> ")
            fim = input("Nodo final -> ")
            print(s.greedy(inicio, fim))
            l = input("prima enter para continuar")
        elif exit == 9:
            node = input("Escolha o node para mudar o clima -> ")
            clima = input("Escolha o clima para modificar -> ")
            s.map.change_Node_Weather(node,clima)
            l = input("prima enter para continuar")
        else:
            print("Input inválido :(")
            l = input("prima enter para continuar")
        '''

if __name__ == "__main__":
    main()