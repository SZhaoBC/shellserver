FROM python:3.14-slim

WORKDIR /app

# Install uv in the base image.
RUN pip install --no-cache-dir uv

# Copy dependency manifests first for better layer caching.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

# Copy the application code.
COPY server.py ./
COPY resource ./resource

# Run the app the same way as local development.
CMD ["uv", "run", "server.py"]
