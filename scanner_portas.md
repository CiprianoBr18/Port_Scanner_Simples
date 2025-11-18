# Scanner de Portas Simples em Python -- Explicação Completa

Este é um script básico e educativo para verificar se certas portas
estão abertas ou fechadas em um IP ou domínio.

> **IMPORTANTE**: Use apenas em sistemas que você possui ou tem
> autorização explícita para testar!

------------------------------------------------------------------------

## Código completo

``` python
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
```

------------------------------------------------------------------------

# Explicação linha por linha

  ----------------------------------------------------------------------------
  Linha            Código                     Explicação
  ---------------- -------------------------- --------------------------------
  1                `import socket`            Importa o módulo responsável por
                                              comunicação de rede (TCP/UDP).

  2                `import time`              Importa funções relacionadas ao
                                              tempo, como `sleep()` e medição
                                              de duração.

  4                `print("ATENÇÃO...")`      Exibe aviso ético sobre uso
                                              responsável.

  6                `Host = input(...)`        Solicita o IP ou domínio que
                                              será escaneado.

  7                `print(f"...{Host}...")`   Mostra mensagem dizendo que o
                                              scanner começou.

  8                `time.sleep(1)`            Pausa opcional para dar tempo de
                                              leitura.

  10               `portas = [...]`           Lista de portas comuns para
                                              verificar. `<br>`{=html} • 80 →
                                              HTTP `<br>`{=html} • 443 → HTTPS
                                              `<br>`{=html} • 22 → SSH
                                              `<br>`{=html} • 3389 → RDP
                                              `<br>`{=html} • 139/445 → SMB
                                              `<br>`{=html} • 1433 → SQL
                                              Server `<br>`{=html} • 389 →
                                              LDAP `<br>`{=html} • 123 → NTP
                                              `<br>`{=html} • 25/465/587 →
                                              SMTP

  12--22           `def scan_port(...)`       Define função que testa
                                              individualmente cada porta.

  13               `socket.socket(...)`       Cria um socket TCP (AF_INET =
                                              IPv4).

  14               `sock.settimeout(1)`       Timeout evita travamentos caso o
                                              host não responda.

  15               `connect_ex`               • Retorno 0 → porta aberta
                                              `<br>`{=html} • Outro valor →
                                              fechada ou filtrada

  16               `sock.close()`             Fecha o socket (boa prática).

  18--21           `if resultado == 0:`       Mostra se a porta está aberta ou
                                              fechada.

  20               `time.sleep(0.2)`          Pausa mínima para não encher o
                                              terminal muito rápido.

  23               `inicio = time.time()`     Marca o momento exato do início
                                              do scan.

  25--26           `for port in portas:`      Loop para testar cada porta da
                                              lista.

  28               `fim = time.time()`        Marca o fim do processo.

  29               `fim - inicio`             Calcula o tempo total gasto.
  ----------------------------------------------------------------------------

------------------------------------------------------------------------

# Como executar

1.  Salve o código como **scanner_portas.py**\

2.  Abra o terminal na pasta onde o arquivo está salvo\

3.  Execute:

    ``` bash
    python scanner_portas.py
    ```

4.  Digite o IP ou domínio quando solicitado

------------------------------------------------------------------------

# Como melhorar o script

-   Adicionar mais portas\
-   Escaneamento multithread\
-   Detectar automaticamente serviços comuns\
-   Exportar relatório para `.txt`\
-   Adicionar cores no terminal\
-   Escanear grandes intervalos de portas\
-   Criar interface gráfica (Tkinter)

------------------------------------------------------------------------

Se quiser uma versão **turbinada**, posso gerar para você! 🔥
