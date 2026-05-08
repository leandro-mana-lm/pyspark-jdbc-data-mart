FROM python:3.10-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="${JAVA_HOME}/bin:${PATH}"

RUN apt-get update && apt-get install -y --no-install-recommends \
    bash \
    curl \
    git \
    procps \
    tini \
    wget \
    openjdk-17-jre-headless \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --upgrade pip setuptools wheel uv

ARG USERNAME=appuser
ARG USER_UID=1000
ARG USER_GID=${USER_UID}

RUN groupadd --gid ${USER_GID} ${USERNAME} \
    && useradd --uid ${USER_UID} --gid ${USER_GID} -m -s /bin/bash ${USERNAME} \
    && mkdir -p /workspace/app /opt/spark/jars/custom \
    && chown -R ${USERNAME}:${USERNAME} /workspace

COPY scripts/download_jdbc_drivers.sh /tmp/download_jdbc_drivers.sh

RUN chmod +x /tmp/download_jdbc_drivers.sh \
    && /tmp/download_jdbc_drivers.sh /opt/spark/jars/custom \
    && rm /tmp/download_jdbc_drivers.sh

WORKDIR /workspace/app
USER ${USERNAME}

CMD ["sleep", "infinity"]
