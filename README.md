# Sistema de Assistência Técnica

Sistema de cadastro de clientes, técnicos e peças para uma assistência técnica. O sistema utiliza Python, sockets TCP e MySQL para realizar a comunicação entre o cliente e o servidor.

## Tecnologias utilizadas

- Python
- MySQL
- Sockets TCP
- CustomTkinter

## Organização dos arquivos

- `server.py`: servidor responsável por receber as solicitações.
- `clientes.py`: operações relacionadas aos clientes.
- `tecnicos.py`: operações relacionadas aos técnicos.
- `pecas.py`: operações relacionadas às peças.
- `conexao.py`: conexão com o banco de dados.
- `tela_clientes.py`: interface gráfica do sistema.
- `comunicacao.py`: comunicação entre cliente e servidor.
- `banco.sql`: criação das tabelas do banco de dados.

## Como executar

1. Instale as dependências com pip install -r requirements.txt.
2. Execute o arquivo banco.sql no MySQL.
3. Configure o usuário e a senha do banco no arquivo conexao.py.
4. Inicie o servidor executando python server.py.
5. Abra outro terminal e execute python tela_clientes.py.
6. Clique em Conectar na tela do sistema. O endereço padrão é 127.0.0.1 e a porta é 5000.