import socket
import time

print("ATENÇÃO: Só escaneie sistemas com permissão!\n")

Host = input("Digite o IP ou domínio a ser verificado: ")
print(f"\nIniciando a verificação de portas em {Host}...\n")
time.sleep(1)

portas = [80, 443, 22, 3389, 139, 445, 1433, 389, 123, 25, 465, 587]

def scan_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    resultado = sock.connect_ex((host, port))
    sock.close()

    if resultado == 0:
        print(f"[ABERTA]  Porta {port}")
    else:
        print(f"[FECHADA] Porta {port}")
        time.sleep(0.2)

inicio = time.time()

for port in portas:
    scan_port(Host, port)

fim = time.time()
print(f"\nVerificação concluída em {fim - inicio:.2f} segundos.")
