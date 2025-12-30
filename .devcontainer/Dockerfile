FROM ghcr.io/astral-sh/uv:python3.12-bookworm

# System packages for building scientific Python wheels and libraries used in the roadmap
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       build-essential \
       git \
       curl \
       pkg-config \
       cmake \
    && rm -rf /var/lib/apt/lists/*

RUN curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to /usr/local/bin

ENV UV_HTTP_TIMEOUT=10000
ENV UV_CACHE_DIR=/root/.cache/uv

# Copy only the pyproject.toml first (which we know exists)
COPY pyproject.toml ./
# Copy uv.lock only if it exists
COPY uv.lock* ./

# Install all dependencies (including dev) during build
# This avoids running uv sync again at container startup
RUN if [ -f uv.lock ]; then \
    uv sync --frozen; \
    else \
    uv sync; \
    fi

# Default workdir will be set by devcontainer.json
