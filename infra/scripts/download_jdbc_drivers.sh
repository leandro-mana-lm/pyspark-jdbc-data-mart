#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${1:-/opt/spark/jars/custom}"

mkdir -p "${TARGET_DIR}"

echo "Baixando drivers JDBC para: ${TARGET_DIR}"

wget -O "${TARGET_DIR}/postgresql.jar" \
  "https://jdbc.postgresql.org/download/postgresql-42.7.10.jar"

wget -O "${TARGET_DIR}/mysql.jar" \
  "https://repo1.maven.org/maven2/com/mysql/mysql-connector-j/9.6.0/mysql-connector-j-9.6.0.jar"

wget -O "${TARGET_DIR}/ojdbc11.jar" \
  "https://repo1.maven.org/maven2/com/oracle/database/jdbc/ojdbc11/23.26.1.0.0/ojdbc11-23.26.1.0.0.jar"

wget -O "${TARGET_DIR}/mssql-jdbc.jar" \
  "https://repo1.maven.org/maven2/com/microsoft/sqlserver/mssql-jdbc/13.4.0.jre11/mssql-jdbc-13.4.0.jre11.jar"

echo "Download concluído."
ls -lh "${TARGET_DIR}"
