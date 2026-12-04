# Código Prática 1

import threading
import time

# Cada tarefa usa um tempo de espera simulado, em segundos.
TAREFAS = [
    ("Consulta ao sensor", 1.0),
    ("Leitura do banco de dados", 2.0),
    ("Envio do relatório", 1.5),
]


def executar_tarefa(indice, nome, duracao, resultados):
    """Simula uma E/S e grava sua resposta em uma posição exclusiva da lista."""
    thread = threading.current_thread().name
    print(f"[{thread}] Iniciou: {nome} ({duracao:.1f} s)", flush=True)
    time.sleep(duracao)  # Simula E/S sem ocupar a CPU continuamente.
    resultados[indice] = f"{nome}: concluída"
    print(f"[{thread}] Finalizou: {nome}", flush=True)


def executar_sequencial():
    resultados = [None] * len(TAREFAS)
    inicio = time.perf_counter()
    for indice, (nome, duracao) in enumerate(TAREFAS):
        executar_tarefa(indice, nome, duracao, resultados)
    return time.perf_counter() - inicio, resultados


def executar_com_threads():
    resultados = [None] * len(TAREFAS)
    threads = []
    inicio = time.perf_counter()

    # Criar: cada thread recebe os dados da própria tarefa.
    for indice, (nome, duracao) in enumerate(TAREFAS):
        thread = threading.Thread(
            target=executar_tarefa,
            args=(indice, nome, duracao, resultados),
            name=f"Thread-{indice + 1}",
        )
        threads.append(thread)

    # Iniciar todas antes de esperar: permite sobreposição das tarefas.
    for thread in threads:
        thread.start()

    # Aguardar todas: os resultados estão prontos após os join().
    for thread in threads:
        thread.join()

    return time.perf_counter() - inicio, resultados


def main():
    print("\n=== PRÁTICA 1: EXECUÇÃO SEQUENCIAL ===")
    tempo_seq, resultado_seq = executar_sequencial()
    print(f"Tempo sequencial: {tempo_seq:.2f} s")
    print("Resultados:", resultado_seq)

    print("\n=== PRÁTICA 1: EXECUÇÃO COM THREADS ===")
    tempo_thr, resultado_thr = executar_com_threads()
    print(f"Tempo com threads: {tempo_thr:.2f} s")
    print("Resultados:", resultado_thr)

    ganho = tempo_seq / tempo_thr
    print(f"\nRazão de tempos (sequencial / threads): {ganho:.2f}x")
    print("Observação: este exemplo simula tarefas limitadas por E/S, não CPU.")


if __name__ == "__main__":
    main()
