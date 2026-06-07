import time
import random
import string
import sys
import matplotlib.pyplot as plt
import numpy as np

sys.setrecursionlimit(5000)


def ed_memoization(s1, s2):
    memo = {}
    
    def helper(i, j):
        if (i, j) in memo:
            return memo[(i, j)]
        
        if i == 0:
            return j
        if j == 0:
            return i
        
        if s1[i-1] == s2[j-1]:
            res = helper(i-1, j-1)
        else:
            res = 1 + min(
                helper(i, j-1),    
                helper(i-1, j),    
                helper(i-1, j-1)   
            )
        
        memo[(i, j)] = res
        return res

    return helper(len(s1), len(s2))


def ed_iterative(s1, s2):
    m, n = len(s1), len(s2)

    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
        

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i][j-1],   
                    dp[i-1][j],    
                    dp[i-1][j-1]   
                )
                
    return dp[m][n]


def generate_random_string(length):
    """Gera uma string aleatória de um tamanho específico."""
    return ''.join(random.choices(string.ascii_lowercase, k=length))

def run_experiment():

    input_sizes = [int(x) for x in np.linspace(10, 300, 20)] 
    
    times_memo = []
    times_iter = []
    
    print("Iniciando o experimento...")
    print(f"{'Tamanho (N)':<15}{'Média Memo (ms)':<20}{'Média Iter (ms)':<20}{'Status Verificação'}")
    print("-" * 70)

    for n in input_sizes:
        total_time_memo = 0
        total_time_iter = 0
        
        num_tests = 10
        for _ in range(num_tests):

            s1 = generate_random_string(n)
            s2 = generate_random_string(n)

            start_time = time.perf_counter()
            res_memo = ed_memoization(s1, s2)
            end_time = time.perf_counter()
            total_time_memo += (end_time - start_time)
            
            start_time = time.perf_counter()
            res_iter = ed_iterative(s1, s2)
            end_time = time.perf_counter()
            total_time_iter += (end_time - start_time)

            if res_memo != res_iter:
                raise ValueError(f"ERRO: Os algoritmos divergiram para as strings! Memo: {res_memo}, Iter: {res_iter}")
        total_time_memo *= 1000
        total_time_iter *= 1000

        avg_time_memo = total_time_memo / num_tests
        avg_time_iter = total_time_iter / num_tests
        
        times_memo.append(avg_time_memo)
        times_iter.append(avg_time_iter)
        
        print(f"{n:<15}{avg_time_memo:<20.6f}{avg_time_iter:<20.6f}{'OK (Respostas Iguais)'}")


    plt.figure(figsize=(10, 6))
    plt.plot(input_sizes, times_memo, label='Recursivo com Memoização', marker='o', color='blue')
    plt.plot(input_sizes, times_iter, label='Iterativo (Bottom-Up)', marker='s', color='orange')
    
    plt.title('Comparação de Tempo de Execução: Distância de Edição')
    plt.xlabel('Tamanho da Entrada (N)')
    plt.ylabel('Tempo Médio de Execução (milisegundos)')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()

    nome_arquivo_grafico = "resultado_distancia_edicao.png"
    plt.savefig(nome_arquivo_grafico, dpi=150, bbox_inches='tight')
    plt.close() 
    
    print("\n" + "="*50)
    print(f"Sucesso! O gráfico foi salvo em: {nome_arquivo_grafico}")
    print("Agora ele está acessível de forma estática para a sua entrega.")
    print("="*50)

if __name__ == "__main__":
    run_experiment()