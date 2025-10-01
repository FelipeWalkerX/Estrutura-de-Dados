import sys
import random
import time

# -----------Bubble Sort-------------

def bubble_sort(lista):
    n = len(lista)
    # O loop interno "flutua" o maior elemento para o final da parte não ordenada
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

# -----------Insertion Sort-------------

def insertion_sort(lista):
    n = len(lista)
    for i in range(1, n):
        chave = lista[i]
        aux = i - 1
        # Move os elementos da parte ordenada que são maiores que a chave
        # para abrir espaço para a inserção.
        while aux >= 0 and lista[aux] > chave:
            lista[aux + 1] = lista[aux]
            aux = aux - 1
        # Insere a chave na sua posição correta
        lista[aux + 1] = chave
    return lista

# -----------Selection Sort-------------

def selection_sort(lista):
    n = len(lista)
    for i in range(n):
        # Encontra o índice do menor elemento na parte não ordenada da lista
        n_minimo = i
        for j in range(i + 1, n):
            if lista[j] < lista[n_minimo]:
                n_minimo = j
        # Troca o menor elemento encontrado com o primeiro elemento da parte não ordenada
        lista[i], lista[n_minimo] = lista[n_minimo], lista[i]
    return lista

# -----------Merge Sort-------------

def merge(lista, inicio, meio, fim):
  # Cria sublistas temporárias para a esquerda e direita
  esq = lista[inicio:meio]
  dir = lista[meio:fim]
  i = j = 0

  # Intercala as sublistas de volta na lista principal de forma ordenada
  for k in range(inicio, fim):
    if i >= len(esq):
      lista[k] = dir[j]
      j = j + 1
    elif j >= len(dir):
      lista[k] = esq[i]
      i = i + 1
    elif esq[i] < dir[j]:
      lista[k] = esq[i]
      i = i + 1
    else:
      lista[k] = dir[j]
      j = j + 1

def mergesort(lista, inicio = 0, fim = None):
  if fim is None:
    fim = len(lista)
  # Condição de parada da recursão: a lista precisa ter mais de um elemento
  if (fim - inicio > 1):
    meio = (fim + inicio) // 2
    mergesort(lista, inicio, meio)  # Divide a metade esquerda
    mergesort(lista, meio, fim)     # Divide a metade direita
    merge(lista, inicio, meio, fim) # Junta as metades ordenadamente
  return lista

# -----------Quick Sort-------------

def partition(lista, inicio, fim):
  pivo = lista[fim]   # O último elemento é escolhido como pivô
  esq = inicio
  # Reorganiza a lista: move todos os elementos menores que o pivô para a esquerda
  for dir in range(inicio, fim):
    if lista[dir] <= pivo:
      lista[dir], lista[esq] = lista[esq], lista[dir]
      esq = esq + 1
  # Coloca o pivô em sua posição final correta
  lista[esq], lista[fim] = lista[fim], lista[esq]
  return esq  # Retorna o índice do pivô

def quicksort(lista, inicio = 0, fim=None):
  if fim is None:
    fim = len(lista)-1
  if inicio < fim:
    p = partition(lista, inicio, fim)
    quicksort(lista, inicio, p-1)  # Ordena recursivamente a sublista à esquerda do pivô
    quicksort(lista, p+1, fim)     # Ordena recursivamente a sublista à direita do pivô
  return lista


# -----------Heap Sort-------------

def max_heapify(vetor, n, i):
    L = 2 * i + 1
    R = 2 * i + 2
    MAIOR = i

    # Verifica se os filhos existem e se são maiores que o pai
    if L < n and vetor[L] > vetor[MAIOR]:
        MAIOR = L
    if R < n and vetor[R] > vetor[MAIOR]:
        MAIOR = R

    # Se um filho for maior, troca com o pai e corrige a sub-árvore afetada
    if MAIOR != i:
        vetor[i], vetor[MAIOR] = vetor[MAIOR], vetor[i]
        max_heapify(vetor, n, MAIOR)

def build_max_heap(vetor):
    n = len(vetor)
    # Transforma a lista em um heap máximo, começando do último nó pai
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(vetor, n, i)

def heapsort(vetor):
    n = len(vetor)
    build_max_heap(vetor)
    # Extrai o maior elemento (a raiz) e o move para o final da lista
    for i in range(n - 1, 0, -1):
        vetor[0], vetor[i] = vetor[i], vetor[0]
        # Corrige o heap restante para manter a propriedade de heap máximo
        max_heapify(vetor, i, 0)
    return vetor


# -----------Shell Sort-------------

def shell_sort(lista):
    n = len(lista)
    # Começa com um gap grande e o reduz pela metade a cada iteração
    gap = n // 2
    while gap > 0:
        # Faz um insertion sort "com pulos" (gaps)
        for i in range(gap, n):
            temp = lista[i]
            j = i
            # Move os elementos anteriores (com base no gap) que são maiores
            while j >= gap and lista[j - gap] > temp:
                lista[j] = lista[j - gap]
                j -= gap
            lista[j] = temp
        gap //= 2
    return lista

# -----------MAIN-------------

def main():
    # Pega os nomes dos arquivos da linha de comando
    arquivo_entrada = sys.argv[1]
    arquivo_saida = sys.argv[2]

    # Lê as linhas do arquivo de entrada
    f = open(arquivo_entrada, "r")
    linhas = f.read().strip().splitlines()
    f.close()

    # Pega o tamanho (n) e o modo de geração do vetor
    n = int(linhas[0])
    modo = linhas[1].strip().lower()

    # Cria o vetor com base no modo escolhido do arquivo de entrada
    if modo == 'c':
        vetor = list(range(1, n + 1))
    elif modo == 'd':
        vetor = list(range(n, 0, -1))
    else: # modo 'r'
        vetor = [random.randint(0, 32000) for _ in range(n)]

    # Abre o arquivo de saída para começar a escrever os resultados
    f_saida = open(arquivo_saida, "w")
    print("Iniciando os testes de ordenação...")

    # --- Testes de Ordenação ---
    print("Executando insertionSort...")
    copia = vetor.copy()
    inicio = time.time()
    ordenado = insertion_sort(copia)
    fim = time.time()
    tempo = (fim - inicio) * 1000
    f_saida.write(f"insertionSort: {' '.join(map(str, ordenado))}, {tempo:.4f} ms\n")

    print("Executando selectionSort...")
    copia = vetor.copy()
    inicio = time.time()
    ordenado = selection_sort(copia)
    fim = time.time()
    tempo = (fim - inicio) * 1000
    f_saida.write(f"selectionSort: {' '.join(map(str, ordenado))}, {tempo:.4f} ms\n")

    print("Executando bubbleSort...")
    copia = vetor.copy()
    inicio = time.time()
    ordenado = bubble_sort(copia)
    fim = time.time()
    tempo = (fim - inicio) * 1000
    f_saida.write(f"bubbleSort: {' '.join(map(str, ordenado))}, {tempo:.4f} ms\n")

    print("Executando mergeSort...")
    copia = vetor.copy()
    inicio = time.time()
    ordenado = mergesort(copia)
    fim = time.time()
    tempo = (fim - inicio) * 1000
    f_saida.write(f"mergeSort: {' '.join(map(str, ordenado))}, {tempo:.4f} ms\n")

    print("Executando quickSort...")
    copia = vetor.copy()
    inicio = time.time()
    ordenado = quicksort(copia)
    fim = time.time()
    tempo = (fim - inicio) * 1000
    f_saida.write(f"quickSort: {' '.join(map(str, ordenado))}, {tempo:.4f} ms\n")

    print("Executando heapSort...")
    copia = vetor.copy()
    inicio = time.time()
    ordenado = heapsort(copia)
    fim = time.time()
    tempo = (fim - inicio) * 1000
    f_saida.write(f"heapSort: {' '.join(map(str, ordenado))}, {tempo:.4f} ms\n")

    print("Executando shellSort...")
    copia = vetor.copy()
    inicio = time.time()
    ordenado = shell_sort(copia)
    fim = time.time()
    tempo = (fim - inicio) * 1000
    f_saida.write(f"shellSort: {' '.join(map(str, ordenado))}, {tempo:.4f} ms\n")

    # Fecha o arquivo de saída no final
    f_saida.close()
    print(f"Arquivo de saída '{arquivo_saida}' gerado com sucesso!")

main()

