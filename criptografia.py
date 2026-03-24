import os
from cryptography.fernet import Fernet
import subprocess
from datetime import datetime
import platform

# Criando uma varíavel que recebe o caminho da pasta atual.
pasta_logs = os.path.join(os.getcwd(), "logs")
 # Arquivo para onde os arquivos descriptografados irão
pasta_descriptografados = os.path.join(os.getcwd(), "arquivos")

if not os.path.exists(pasta_logs):
    os.makedirs(pasta_logs)

if not os.path.exists(pasta_descriptografados):
    os.makedirs(pasta_descriptografados)


# Gerando a data e hora para o nome do arquivo.
data = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
# comando_netstat = subprocess.run(["netstat", "-tuln"], capture_output=True, text=True)
# MELHORIA: aqui foi utilizado a biblioteca plataform para o scrit rodar em windows e linux
if platform.system() == "Windows":
    comando_netstat = subprocess.run(["netstat", "-ano"], capture_output=True, text=True)
else:
    comando_netstat = subprocess.run(["netstat", "-tuln"], capture_output=True, text=True)

# Criando o arquivo de log e escrevendo o resultado do comando netstat.
with open(os.path.join(pasta_logs, f"log_netstat_{data}.txt"), "w") as f:
    f.write(comando_netstat.stdout)
print("O arquivo de log foi gerado")

# Lendo o conteúdo do arquivo de log.
with open (os.path.join(pasta_logs, f"log_netstat_{data}.txt"), "r")as f:
    conteudo = f.read()
    print(conteudo)

# Criando a chave para criptografia e em seguida a variável que receberá a chave.
chave = Fernet.generate_key()
objeto = Fernet(chave)

#  O .encode tranformará a string em bytes, pois .encrypt só aceita bytes como entrada.
arquivo_criptografado = objeto.encrypt(conteudo.encode())

# Criando o arquivo criptografado e escrevendo o conteúdo criptografado nele
# DETALHE: O modo "wb" é utilizado porque o método encrypt retorna dados em bytes.
# Para salvar corretamente esse tipo de dado em um arquivo, é necessário abrir o arquivo em modo binário.
with open(os.path.join(pasta_logs, f"log_netstat_{data}.enc"), "wb") as f:
    f.write(arquivo_criptografado)

# Salvando a chave.
with open(os.path.join(pasta_logs, f"chave_{data}.key"), "wb") as f:
    f.write(chave)
    
# Removendo o conteúdo que não está criptografado.    
os.remove(os.path.join(pasta_logs, f"log_netstat_{data}.txt"))


# DESCRIPTOGRAFIA

caminho_enc = os.path.join(pasta_logs, f"log_netstat_{data}.enc")
caminho_key = os.path.join(pasta_logs, f"chave_{data}.key")

with open(caminho_key, "rb") as f:
    chave_lida = f.read()

objeto = Fernet(chave_lida)

# Lendo arquivo criptografado
with open(caminho_enc, "rb") as f:
    dados = f.read()

# Descriptografando
dados_originais = objeto.decrypt(dados)

# Salvando arquivo descriptografado
caminho_saida = os.path.join(pasta_descriptografados, f"log_descriptografado_{data}.txt")

with open(caminho_saida, "w") as f:
    f.write(dados_originais.decode())

print("Arquivo descriptografado com sucesso")