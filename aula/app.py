import time
from concurrent.futures import ThreadPoolExecutor

# carregar números
with open("numero2.txt", "r", encoding="utf-8", errors="ignore") as f:
    numeros = [float(x.strip()) for x in f]

# ---------------- SERIAL ----------------
inicio = time.time()

soma_serial = sum(numeros)

fim = time.time()
tempo_serial = fim - inicio

print("Soma Serial:", soma_serial)
print("Tempo Serial:", tempo_serial)


# ---------------- PARALELO ----------------
def soma_parte(parte):
    return sum(parte)

def executar_paralelo(numeros, threads):
    tamanho = len(numeros) // threads
    partes = []

    for i in range(threads):
        inicio = i * tamanho
        fim = len(numeros) if i == threads - 1 else (i + 1) * tamanho
        partes.append(numeros[inicio:fim])

    start = time.time()

    with ThreadPoolExecutor(max_workers=threads) as executor:
        resultados = list(executor.map(soma_parte, partes))

    total = sum(resultados)
    end = time.time()

    return total, end - start


threads_lista = [2, 4, 8, 12]

print("\n--- PARALELO ---")

for t in threads_lista:
    resultado, tempo = executar_paralelo(numeros, t)

    speedup = tempo_serial / tempo
    eficiencia = speedup / t

    print(f"\nThreads: {t}")
    print(f"Tempo: {tempo}")
    print(f"Speedup: {speedup}")
    print(f"Eficiência: {eficiencia}")