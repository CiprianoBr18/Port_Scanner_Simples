Markdown# Scanner de Portas Simples em Python

[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## O que é este script?

Este é um **scanner de portas TCP básico e educativo** escrito em Python puro (sem dependências externas).  
Ele verifica se algumas das portas mais comuns estão **abertas** ou **fechadas** em um determinado IP ou domínio.

### Portas verificadas por padrão
| Porta | Serviço comum                  |
|------|--------------------------------|
| 80    | HTTP (web)                     |
| 443   | HTTPS (web segura)             |
| 22    | SSH                            |
| 3389  | RDP (Área de Trabalho Remota Windows) |
| 139   | NetBIOS / SMB                  |
| 445   | SMB (compartilhamento de arquivos Windows) |
| 1433  | Microsoft SQL Server           |
| 389   | LDAP                           |
| 123   | NTP (hora)                     |
| 25    | SMTP (envio de e-mail)         |
| 465   | SMTPS (e-mail criptografado)   |
| 587   | SMTP Submission (envio autenticado) |

## ⚠️ Aviso Ético e Legal

**NUNCA** use este script em máquinas, redes ou sistemas que você não possui ou não tenha permissão explícita por escrito para testar.  
Escaneamento de portas sem autorização pode ser considerado crime em muitos países (no Brasil, pode violar o artigo 154-A do Código Penal).

Use apenas em:
- Seus próprios computadores
- Sua própria rede doméstica/empresarial
- Laboratórios de teste (ex: TryHackMe, Hack The Box, máquinas virtuais próprias)
- Ambientes onde você recebeu permissão por escrito

## Como usar

1. Salve o código em um arquivo chamado `scanner.py` (ou o nome que preferir)
2. Abra o terminal (Windows: CMD/PowerShell, Linux/macOS: Terminal)
3. Execute:

```bash
python scanner.py

Digite o IP ou domínio quando solicitado, por exemplo:
192.168.1.1
scanme.nmap.org (site autorizado para testes)
google.com

Aguarde o resultado!

Exemplo de saída
textATENÇÃO: Só escaneie sistemas com permissão!

Digite o IP ou domínio a ser verificado: scanme.nmap.org

Iniciando a verificação de portas em scanme.nmap.org...

[FECHADA] Porta 80
[ABERTA]  Porta 22
[FECHADA] Porta 443
[ABERTA]  Porta 80
...
Verificação concluída em 12.45 segundos.
Requisitos

Python 3.6 ou superior (já vem instalado na maioria das distros Linux e no macOS)
No Windows: baixe em https://python.org

Nenhuma biblioteca extra é necessária!
Como melhorar (próximos passos)
Se quiser evoluir o script, aqui vão algumas ideias legais:

 Permitir que o usuário escolha as portas ou um intervalo (ex: 1-1024)
 Usar threads para escanear várias portas ao mesmo tempo (fica MUITO mais rápido)
 Detectar o serviço e versão (banner grabbing)
 Colorir a saída (verde para aberta, vermelho para fechada)
 Salvar o resultado em um arquivo .txt ou .csv
 Interface gráfica com Tkinter ou web com Flask

Se quiser a versão turbinada com cores + threads + mais portas, me avisa que eu mando na hora! 🚀
Licença
MIT © 2025 - Sinta-se à vontade para usar, modificar e distribuir.
Divirta-se aprendendo rede e segurança da informação de forma responsável!