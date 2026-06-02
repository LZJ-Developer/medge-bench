FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    curl \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

COPY data/ /app/data/

RUN pip3 install --no-cache-dir --break-system-packages \
    torch --index-url https://download.pytorch.org/whl/cpu \
    && pip3 install --no-cache-dir --break-system-packages \
    torchvision --index-url https://download.pytorch.org/whl/cpu \
    scanpy \
    anndata \
    scipy \
    numpy \
    pandas \
    scikit-learn \
    matplotlib \
    seaborn \
    openpyxl

WORKDIR /app

RUN mkdir -p /app/output

ENV PYTHONPATH=/app/data/LINGER-main:$PYTHONPATH
