from graph import Graph
from node import Node
from state import State

def main():
    g = Graph()
    s = State()
    s.create_state()
    n_ticks = 0

    choose_algorithm(s)
    while True:
        print(f"Tick number: {n_ticks}")

        print(s.get_vehicle_states())
        print("\tEnter - Avançar um tick")
        print("\t1 - Imprimir Grafo")
        print("\t2 - Desenhar Grafo")
        print("\t3 - Mudar algoritmo")
        print("\t4 - Mudar Clima das rotas de um nodo")
        print("\t5 - Mudar Clima de uma rota")
        print("\t6 - Avançar N ticks")
        print("\t0 - Sair")
        
        option = input("Introduza a sua opcão -> ")
        
        if not option:
            s.update_state()
            n_ticks += 1
            continue

        if option.isdigit() and 0 <= int(option) <= 6:
            option = int(option)
            if option == 0:
                print("Saindo...")
                break
            elif option == 1:
                print("1")
                print(s.print_graph())
                print("2")
                l = input("Prima enter para continuar")
            elif option == 2:
                s.draw_graph()
                l = input("Prima enter para continuar")
            elif option == 3:
                choose_algorithm(s)
                l = input("Prima enter para continuar")
            elif option == 4:
                change_weather(s)
                l = input("Prima enter para continuar")
            elif option == 5:
                change_route_weather(s)
                l = input("Prima enter para continuar")
            elif option == 6:
                n_ticks = advance_ticks(s, n_ticks)
                l = input("Prima enter para continuar")

        else:
            print("Input inválido")
            l = input("Prima enter para continuar")


def choose_algorithm(s) :
    while(True):
        print("Escolha o algoritmo")
        print("\tAlgoritmos 'Real Time':")
        print("\t\t1-Menor Custo")
        print("\t\t2-Greedy")
        print("\t\t3-Greedy + Menor Custo")
        print("\tAlgoritmos 'A Priori':")
        print("\t\t4-DFS")
        print("\t\t5-BFS")
        print("\t\t6-Custo Uniforme")
        print("\t\t7-A*")
        print("\t\t8-Dijkstra")
        option = input("Introduza a sua opcão -> ")
        if option.isdigit() and 1 <= int(option) <= 9:
            s.choose_algorithm(int(option))
            break
        else:
            print("Input inválido")

def change_weather(s):
    while(True):
        option = input("Escolhe um nodo no grafo -> ")
        print("Escolhe uma opção de clima, para mudar todas as rotas desse nodo")
        print("\t1 - Céu limpo")
        print("\t2 - Tempestade")
        print("\t3 - Nuvem de Cinzas")
        option2 = input("Selecione uma opção -> ")
        if option2.isdigit() and 1 <= int(option2) <= 3:
            result = s.change_weather(option, option2)
            if not result:
                print("A operação falhou")
            else:
                print("Operação concluída com sucesso")
            break
        else:
            print("Opção inválida")

def change_route_weather(s):
    while (True):
        print("Escolhe os nodos que formam a rota que quer mudar no grafo")
        node1 = input("Primeiro Nodo -> ")
        node2 = input("Segundo Nodo -> ")
        print("Escolhe uma opção de clima, para a rota escolhida")
        print("\t1 - Céu limpo")
        print("\t2 - Tempestade")
        print("\t3 - Nuvem de Cinzas")
        option = input("Selecione uma opção -> ")
        if option.isdigit() and 1 <= int(option) <= 3:
            result = s.change_route_weather(node1, node2, option)
            if not result:
                print("A operação falhou")
            else:
                print("Operação concluída com sucesso")
            break
        else:
            print("Opção inválida")

def advance_ticks(s, n_ticks):
    while(True):
        option = input("Seleciona quantos ticks pretende avançar -> ")
        if option.isdigit():
            for i in range(0, int(option)):
                s.update_state()
            n_ticks += int(option)
            print(f"Foram avançados {option} ticks")
            return n_ticks
        else:
            print("Opção inválida")


if __name__ == "__main__":
    main()