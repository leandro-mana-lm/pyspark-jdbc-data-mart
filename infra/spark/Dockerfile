FROM apache/spark:3.5.8-scala2.12-java17-python3-ubuntu

USER root

RUN apt-get update && apt-get install -y --no-install-recommends \
    wget \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/spark/jars/custom

COPY app/scripts/download_jdbc_drivers.sh /tmp/download_jdbc_drivers.sh

RUN chmod +x /tmp/download_jdbc_drivers.sh \
    && /tmp/download_jdbc_drivers.sh /opt/spark/jars/custom \
    && rm /tmp/download_jdbc_drivers.sh
