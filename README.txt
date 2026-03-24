# 🔐 Monitor de Rede com Criptografia

Este é um projeto com fins educacionais, criado para testar ideias relacionadas à automação e segurança da informação.

O script utiliza a biblioteca "cryptography.fernet" para realizar a criptografia de dados. Neste caso, o- Este projeto é apenas para fins de estudo que é criptografado é a saída do comando `netstat`, que mostra as conexões e portas ativas no sistema.

## ⚙️ Como funciona

Ao executar o código, o script:

- Coleta informações de rede utilizando o comando `netstat`
- Salva essas informações em um arquivo de log
- Criptografa o conteúdo do log
- Remove o arquivo original (não criptografado)
- Realiza a descriptografia e salva o resultado separadamente

## 📂 Estrutura de pastas

Após a execução, duas pastas são criadas automaticamente:

- logs/  
  Contém:
  - Arquivo criptografado (`.enc`)
  - Chave de criptografia (`.key`)

- arquivos/  
  Contém:
  - Arquivo descriptografado para leitura

## ⚠️ Observações

- Não é recomendado compartilhar arquivos `.key`, pois eles permitem a descriptografia dos dados
