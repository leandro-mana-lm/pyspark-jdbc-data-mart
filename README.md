# PySpark Lab — Template de stack por projeto

Template de ambiente local para desenvolvimento com **PySpark + Docker + uv + VS Code Dev Container**.

## 1. Objetivo

Este repositório entrega uma stack local pronta para uso, com:

- infraestrutura Spark dedicada ao projeto
- container `app` preparado para desenvolvimento
- integração com `uv`
- integração com VS Code Dev Container
- suporte opcional a database local via Docker Compose
- suporte a integração JDBC com bancos externos já existentes
- download automático dos drivers JDBC suportados no build das imagens

A proposta é fornecer um **ambiente base**, não um framework de aplicação.

O usuário pode:

- criar a própria `SparkSession`
- definir seus próprios paths
- usar ou não `src/`, `tests`, `notebooks`
- organizar o projeto da forma que preferir
- escolher entre usar apenas a stack base, adicionar PostgreSQL, MySQL, Oracle ou SQL Server local
- integrar um banco externo já existente

## 2. Arquitetura

A stack possui 3 serviços principais:

- `spark-master`
- `spark-worker`
- `app`

Opcionalmente, o projeto também pode subir **um serviço adicional de database**, conforme o cenário:

- `db-postgres`
- `db-mysql`
- `db-oracle`
- `db-sqlserver`

### `spark-master`
Responsável pelo cluster manager do Spark.

### `spark-worker`
Executa as tarefas distribuídas do cluster.

### `app`
Ambiente de desenvolvimento e execução do projeto, contendo:

- Python 3.10
- `uv`
- dependências Python do projeto
- código-fonte
- notebooks
- testes

### `db-postgres` (opcional)
Serviço opcional para laboratório local com PostgreSQL.

### `db-mysql` (opcional)
Serviço opcional para laboratório local com MySQL.

### `db-oracle` (opcional)
Serviço opcional para laboratório local com Oracle Free.

### `db-sqlserver` (opcional)
Serviço opcional para laboratório local com SQL Server.

## 3. Estrutura de pastas

```text
<path-do-projeto>/
├─ compose.yaml
├─ compose.db.postgres.yaml
├─ compose.db.mysql.yaml
├─ compose.db.oracle.yaml
├─ compose.db.sqlserver.yaml
├─ .env.example
├─ .gitignore
├─ README.md
├─ infra/
│  ├─ scripts/
│  │  └─ download_jdbc_drivers.sh
│  └─ spark/
│     ├─ Dockerfile
│     └─ conf/
└─ app/
   ├─ docker/
   │  └─ Dockerfile
   ├─ .devcontainer/
   │  └─ devcontainer.json
   ├─ scripts/
   │  └─ download_jdbc_drivers.sh
   ├─ pyproject.toml
   ├─ uv.lock
   ├─ src/
   ├─ stagefy/
   ├─ tests/
   ├─ notebooks/
   └─ data/
```

## 4. Filosofia da stack

Esta stack é um **template de ambiente**, não um framework de aplicação.

Ela entrega:

- cluster Spark local
- container `app` com Python 3.10
- `uv` como gerenciador de dependências
- integração com VS Code Dev Container
- estrutura inicial de diretórios
- suporte opcional a bancos locais para laboratório
- suporte a uso de JDBC com Spark
- provisionamento automático dos drivers JDBC suportados no build das imagens

Ela **não obriga**:

- uso de `settings.py`
- uso de `src/`
- uso de `jobs/`
- uso de paths específicos
- uso de uma forma única de criar `SparkSession`
- uso obrigatório de um banco específico
- uso obrigatório de banco local

## 5. Pré-requisitos

- Docker Desktop
- WSL2
- VS Code
- extensão Dev Containers

## 6. Imagens base

### Infra Spark
Imagem custom construída a partir de:

- base: `apache/spark:3.5.8-scala2.12-java17-python3-ubuntu`
- Dockerfile: `infra/spark/Dockerfile`

### App
Imagem custom construída a partir de:

- base: `python:3.10-slim-bookworm`
- Dockerfile: `app/docker/Dockerfile`

### PostgreSQL opcional
- `postgres:16`

### MySQL opcional
- `mysql:8.0`

### Oracle opcional
- `gvenzl/oracle-free:23`

### SQL Server opcional
- `mcr.microsoft.com/mssql/server:2022-latest`

## 7. Dependências Python base

### Principais
- `pyspark==3.5.8`
- `pandas<3`
- `openpyxl`

### Dev
- `autopep8`
- `flake8`
- `rope`
- `pylint`
- `ipykernel`
- `ruff`
- `pytest`

## 8. Convenções de caminhos no README

Nos exemplos abaixo:

- substitua `<path-do-projeto>` pelo diretório onde você baixou ou clonou esta stack
- `/workspace/app` é o caminho **dentro do container `app`**
- `/opt/spark/jars/custom` é o caminho **dentro dos containers** onde os drivers JDBC ficam disponíveis nas imagens

## 9. Como subir a stack pela primeira vez

Na raiz do projeto, no host/WSL:

```bash
cd "<path-do-projeto>"
docker compose up -d --build
docker compose exec app bash
```

Depois, dentro do container `app`:

```bash
cd /workspace/app
uv sync
```

### Validação rápida do ambiente

```python
from pyspark.sql import SparkSession

spark = SparkSession.Builder().getOrCreate()

spark.range(5).show()
```

## 10. Uso diário do Docker

### Subir a stack base
```bash
cd "<path-do-projeto>"
docker compose up -d
```

### Entrar no app
```bash
cd "<path-do-projeto>"
docker compose exec app bash
```

### Derrubar a stack
```bash
cd "<path-do-projeto>"
docker compose down
```

### Parar sem remover containers
```bash
cd "<path-do-projeto>"
docker compose stop
```

### Subir novamente após stop
```bash
cd "<path-do-projeto>"
docker compose start
```

## 11. Fluxo com `uv`

### Sincronizar dependências
```bash
uv sync
```

### Adicionar dependência
```bash
uv add pyspark
```

### Rodar script simples
```bash
uv run python main.py
```

### Rodar módulo
```bash
uv run python -m meu_modulo
```

## 12. VS Code e notebooks

Fluxo recomendado:

1. abrir `<path-do-projeto>/app` no VS Code
2. reabrir no Dev Container
3. selecionar o kernel Python do ambiente do container
4. criar e executar notebooks normalmente

## 13. Volumes

### No serviço `app`
- `./app -> /workspace/app`
- `./app/data -> /shared-data`

### No serviço `spark-master`
- nenhum volume adicional obrigatório para os drivers JDBC

### No serviço `spark-worker`
- `./app/data -> /shared-data`

## 14. Contrato de variáveis de ambiente

A stack usa um **padrão híbrido**:

- `DB_*` e `JDBC_*` são o **contrato da aplicação**
- os arquivos `compose.db.*.yaml` usam as variáveis específicas exigidas por cada imagem de banco
- quando houver equivalência simples, os YAMLs dos bancos reaproveitam `DB_NAME`, `DB_USER` e `DB_PASSWORD`

### Variáveis padronizadas da aplicação

```env
DB_VENDOR=
DB_HOST=
DB_PORT=
DB_NAME=
DB_USER=
DB_PASSWORD=

JDBC_URL=
JDBC_DRIVER_CLASS=
JDBC_JAR=
JDBC_READ_TABLE=
JDBC_WRITE_TABLE=
```

### Leitura prática do contrato

- `DB_VENDOR`: fornecedor do banco (`postgres`, `mysql`, `oracle`, `sqlserver`, `external`)
- `DB_HOST`: host do banco
- `DB_PORT`: porta do banco
- `DB_NAME`: nome do database ou service name, conforme o fornecedor
- `DB_USER`: usuário da conexão
- `DB_PASSWORD`: senha da conexão
- `JDBC_URL`: URL JDBC pronta, caso você queira sobrescrever a montagem dinâmica
- `JDBC_DRIVER_CLASS`: classe do driver JDBC
- `JDBC_JAR`: caminho do JAR JDBC dentro do container
- `JDBC_READ_TABLE`: **opcional**, convenção da aplicação para parametrizar a tabela de leitura
- `JDBC_WRITE_TABLE`: **opcional**, convenção da aplicação para parametrizar a tabela de escrita

### Observação importante

`JDBC_READ_TABLE` e `JDBC_WRITE_TABLE` **não são padrão do Spark**.
Elas só fazem sentido se o seu código Python decidir lê-las.


### Drivers JDBC suportados

Os drivers JDBC suportados por esta stack são baixados automaticamente no **build** das imagens do `app`, `spark-master` e `spark-worker`.

Hoje, o fluxo padrão já inclui:

- PostgreSQL
- MySQL
- Oracle
- SQL Server

Ou seja:
- não é necessário manter JARs no repositório
- não é necessário baixar JARs manualmente no host
- para refletir mudanças de versão dos drivers, faça rebuild das imagens

## 15. Uso com PostgreSQL local opcional

### Como subir
```bash
cd "<path-do-projeto>"
docker compose -f compose.yaml -f compose.db.postgres.yaml up -d
```

### Exemplo de `compose.db.postgres.yaml`
```yaml
services:
  db-postgres:
    image: postgres:16
    environment:
      POSTGRES_DB: ${DB_NAME:-app}
      POSTGRES_USER: ${DB_USER:-app}
      POSTGRES_PASSWORD: ${DB_PASSWORD:-app123}
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

### Exemplo de `.env`
```env
DB_VENDOR=postgres
DB_HOST=db-postgres
DB_PORT=5432
DB_NAME=app
DB_USER=app
DB_PASSWORD=app123

JDBC_URL=
JDBC_DRIVER_CLASS=org.postgresql.Driver
JDBC_JAR=/opt/spark/jars/custom/postgresql.jar
JDBC_READ_TABLE=people
JDBC_WRITE_TABLE=people_write_test
```

### Driver JDBC
Os drivers JDBC suportados já são baixados automaticamente no build das imagens.

Se você alterar a estratégia ou a versão dos drivers, faça rebuild:

```bash
cd "<path-do-projeto>"
docker compose up -d --build
```

## 16. Uso com MySQL local opcional

### Como subir
```bash
cd "<path-do-projeto>"
docker compose -f compose.yaml -f compose.db.mysql.yaml up -d
```

### Exemplo de `compose.db.mysql.yaml`
```yaml
services:
  db-mysql:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD:-root123}
      MYSQL_DATABASE: ${DB_NAME:-app}
      MYSQL_USER: ${DB_USER:-app}
      MYSQL_PASSWORD: ${DB_PASSWORD:-app123}
    volumes:
      - mysql_data:/var/lib/mysql

volumes:
  mysql_data:
```

### Exemplo de `.env`
```env
DB_VENDOR=mysql
DB_HOST=db-mysql
DB_PORT=3306
DB_NAME=app
DB_USER=app
DB_PASSWORD=app123

MYSQL_ROOT_PASSWORD=root123

JDBC_URL=
JDBC_DRIVER_CLASS=com.mysql.cj.jdbc.Driver
JDBC_JAR=/opt/spark/jars/custom/mysql.jar
JDBC_READ_TABLE=people
JDBC_WRITE_TABLE=people_write_test
```

### Driver JDBC
Os drivers JDBC suportados já são baixados automaticamente no build das imagens.

Se você alterar a estratégia ou a versão dos drivers, faça rebuild:

```bash
cd "<path-do-projeto>"
docker compose up -d --build
```

## 17. Uso com Oracle local opcional

### Como subir
```bash
cd "<path-do-projeto>"
docker compose -f compose.yaml -f compose.db.oracle.yaml up -d
```

### Exemplo de `compose.db.oracle.yaml`
```yaml
services:
  db-oracle:
    image: gvenzl/oracle-free:23
    environment:
      ORACLE_PASSWORD: ${ORACLE_PASSWORD:-Oracle123}
      APP_USER: ${DB_USER:-app}
      APP_USER_PASSWORD: ${DB_PASSWORD:-app123}
    volumes:
      - oracle_data:/opt/oracle/oradata

volumes:
  oracle_data:
```

### Exemplo de `.env`
```env
DB_VENDOR=oracle
DB_HOST=db-oracle
DB_PORT=1521
DB_NAME=FREEPDB1
DB_USER=app
DB_PASSWORD=app123

ORACLE_PASSWORD=Oracle123

JDBC_URL=
JDBC_DRIVER_CLASS=oracle.jdbc.OracleDriver
JDBC_JAR=/opt/spark/jars/custom/ojdbc11.jar
JDBC_READ_TABLE=PEOPLE
JDBC_WRITE_TABLE=PEOPLE_WRITE_TEST
```

### Driver JDBC
Os drivers JDBC suportados já são baixados automaticamente no build das imagens.

Se você alterar a estratégia ou a versão dos drivers, faça rebuild:

```bash
cd "<path-do-projeto>"
docker compose up -d --build
```

## 18. Uso com SQL Server local opcional

### Como subir
```bash
cd "<path-do-projeto>"
docker compose -f compose.yaml -f compose.db.sqlserver.yaml up -d
```

### Exemplo de `compose.db.sqlserver.yaml`
```yaml
services:
  db-sqlserver:
    image: mcr.microsoft.com/mssql/server:2022-latest
    environment:
      ACCEPT_EULA: "Y"
      MSSQL_PID: "Developer"
      MSSQL_SA_PASSWORD: ${DB_PASSWORD:-SqlServer123!}
    volumes:
      - sqlserver_data:/var/opt/mssql

volumes:
  sqlserver_data:
```

### Exemplo de `.env`
```env
DB_VENDOR=sqlserver
DB_HOST=db-sqlserver
DB_PORT=1433
DB_NAME=app
DB_USER=sa
DB_PASSWORD=SqlServer123!

JDBC_URL=
JDBC_DRIVER_CLASS=com.microsoft.sqlserver.jdbc.SQLServerDriver
JDBC_JAR=/opt/spark/jars/custom/mssql-jdbc.jar
JDBC_READ_TABLE=dbo.people
JDBC_WRITE_TABLE=dbo.people_write_test
```

### Observação
No SQL Server, a padronização é **parcial**:
- `DB_PASSWORD` pode alimentar `MSSQL_SA_PASSWORD`
- `DB_NAME` e `DB_USER` continuam sendo mais úteis na camada da aplicação do que no bootstrap do container

### Driver JDBC
Os drivers JDBC suportados já são baixados automaticamente no build das imagens.

Se você alterar a estratégia ou a versão dos drivers, faça rebuild:

```bash
cd "<path-do-projeto>"
docker compose up -d --build
```

## 19. Uso com banco externo já existente

### Como subir
```bash
cd "<path-do-projeto>"
docker compose up -d
```

### Como funciona

- `spark-master`, `spark-worker` e `app` continuam sendo os 3 serviços principais
- nenhum container adicional de banco é criado
- `DB_*` e `JDBC_*` passam a ser a principal fonte de configuração da conexão
- o driver JDBC correspondente deve estar disponível nas imagens em `/opt/spark/jars/custom`
- para os 4 fornecedores já suportados pela stack, isso acontece automaticamente no build

### Exemplo genérico de `.env`
```env
DB_VENDOR=external
DB_HOST=<host-do-banco>
DB_PORT=<porta-do-banco>
DB_NAME=<nome-do-banco>
DB_USER=<usuario>
DB_PASSWORD=<senha>

JDBC_URL=
JDBC_DRIVER_CLASS=
JDBC_JAR=
JDBC_READ_TABLE=
JDBC_WRITE_TABLE=
```

## 20. Padrão de desenvolvimento recomendado

1. o código Python lê `DB_*` e `JDBC_*`
2. essas variáveis são usadas para montar a conexão JDBC
3. o PySpark usa esses valores no `read` e no `write`
4. essas variáveis podem apontar:
   - para um banco local subido via Docker
   - ou para um banco já existente

### Exemplo conceitual
```python
import os

jdbc_url = os.getenv("JDBC_URL")
db_vendor = os.getenv("DB_VENDOR")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
jdbc_driver = os.getenv("JDBC_DRIVER_CLASS")
jdbc_read_table = os.getenv("JDBC_READ_TABLE")
```

### Recomendação de segurança
Não é aconselhável hardcodear no código:

- `user`
- `password`
- `url`
- `driver`

## 21. Múltiplas stacks ao mesmo tempo

Todas as portas expostas no host devem ser únicas.

Isso vale tanto:
- entre stacks diferentes rodando ao mesmo tempo
- quanto dentro da própria stack

Exemplo incorreto:
- `SPARK_MASTER_UI_PORT=8082`
- `SPARK_WORKER_UI_PORT=8082`

Exemplo correto:
- `SPARK_MASTER_UI_PORT=8082`
- `SPARK_MASTER_PORT=7078`
- `SPARK_WORKER_UI_PORT=8083`

### O que é automático
- nomes de containers
- nomes de networks
- nomes de volumes

### O que pode precisar de ajuste
Somente as **portas host** expostas no `.env`, se duas stacks forem executadas ao mesmo tempo e houver conflito.

## 22. Seleção de fornecedor e cenários suportados

### 1. Stack base sem banco local
```bash
docker compose up -d
```

### 2. Stack com PostgreSQL local
```bash
docker compose -f compose.yaml -f compose.db.postgres.yaml up -d
```

### 3. Stack com MySQL local
```bash
docker compose -f compose.yaml -f compose.db.mysql.yaml up -d
```

### 4. Stack com Oracle local
```bash
docker compose -f compose.yaml -f compose.db.oracle.yaml up -d
```

### 5. Stack com SQL Server local
```bash
docker compose -f compose.yaml -f compose.db.sqlserver.yaml up -d
```

### 6. Stack com banco externo já existente
```bash
docker compose up -d
```

### Resumo por cenário

| Cenário | Serviço extra | Driver esperado | Host JDBC |
|---|---|---|---|
| Base sem banco local | Não | Não se aplica | Não se aplica |
| PostgreSQL local | `db-postgres` | `postgresql.jar` | `db-postgres` |
| MySQL local | `db-mysql` | `mysql.jar` | `db-mysql` |
| Oracle local | `db-oracle` | `ojdbc11.jar` | `db-oracle` |
| SQL Server local | `db-sqlserver` | `mssql-jdbc.jar` | `db-sqlserver` |
| Banco externo | Não | depende do fornecedor | host externo informado no `.env` |

## 23. Checklist rápido de aceitação por fornecedor

### PostgreSQL
1. subir com `compose.db.postgres.yaml`
2. validar `getent hosts db-postgres`
3. validar `SELECT 1` com `psql`
4. testar leitura JDBC com Spark
5. testar escrita JDBC com Spark

### MySQL
1. subir com `compose.db.mysql.yaml`
2. validar `getent hosts db-mysql`
3. validar `SELECT 1` com `mysql`
4. testar leitura JDBC com Spark
5. testar escrita JDBC com Spark

### Oracle
1. subir com `compose.db.oracle.yaml`
2. validar `getent hosts db-oracle`
3. validar `SELECT 1 FROM dual` com `sqlplus`
4. testar leitura JDBC com Spark
5. testar escrita JDBC com Spark

### SQL Server
1. subir com `compose.db.sqlserver.yaml`
2. validar `getent hosts db-sqlserver`
3. validar `SELECT 1` com `sqlcmd`
4. testar leitura JDBC com Spark
5. testar escrita JDBC com Spark

## 24. Reset da stack

### Rebuild normal
```bash
cd "<path-do-projeto>"
docker compose up -d --build
```

### Reset mais forte
```bash
cd "<path-do-projeto>"
docker compose down --remove-orphans
docker compose build --no-cache
docker compose up -d
```

### Reset total
```bash
cd "<path-do-projeto>"
docker compose down -v --remove-orphans
docker compose build --no-cache
docker compose up -d
docker compose exec app bash -lc "cd /workspace/app && uv sync"
```

## 25. Troubleshooting

### 1. `uv` não encontrado no WSL
Use o `uv` **dentro do container `app`**, não no host WSL.

```bash
cd "<path-do-projeto>"
docker compose exec app bash
```

### 2. Notebook não encontra imports
Confirme que:
- o projeto está aberto no Dev Container
- o kernel selecionado é o Python do container
- o código está sendo executado no mesmo ambiente do `uv`

### 3. Mudanças no Dockerfile ou nos YAMLs não refletiram
Reexecute o respectivo `docker compose up -d`.

### 4. Warning do Hadoop no início do job
O warning abaixo é esperado:

```text
WARN NativeCodeLoader: Unable to load native-hadoop library for your platform...
```

### 5. Driver JDBC não encontrado
Confirme que:
- a imagem foi rebuildada após a alteração relacionada aos drivers
- o nome do arquivo corresponde ao usado em `spark.jars` ou em `JDBC_JAR`
- o arquivo existe em `/opt/spark/jars/custom` dentro do container

### 6. Banco local subiu, mas a conexão não funciona
Confirme que:
- o hostname do serviço está correto (`db-postgres`, `db-mysql`, `db-oracle` ou `db-sqlserver`)
- o banco está no mesmo projeto Compose
- as credenciais estão corretas
- a tabela existe no database usado no teste

## 26. O que este template entrega

- ambiente local para PySpark
- infraestrutura Spark dedicada ao projeto
- container `app` pronto para desenvolvimento
- integração com `uv`
- integração com Dev Container
- estrutura inicial de diretórios
- suporte opcional a PostgreSQL local
- suporte opcional a MySQL local
- suporte opcional a Oracle local
- suporte opcional a SQL Server local
- base para integração JDBC com Spark
- provisionamento automático dos drivers JDBC suportados no build das imagens

## 27. O que este template não impõe

- uma arquitetura obrigatória de código
- uma convenção obrigatória de paths
- uma implementação obrigatória de `SparkSession`
- um conjunto obrigatório de jobs, readers, writers ou notebooks
- um fornecedor obrigatório de banco de dados
- uso obrigatório de banco local

## 28. Próximos passos possíveis

- criar sua própria `SparkSession`
- definir sua própria camada de configuração
- estruturar o projeto em `src/`
- criar notebooks e pipelines próprios
- usar a stack como base para novos projetos independentes
- adicionar outros fornecedores JDBC conforme a necessidade do projeto
