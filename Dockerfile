# Build stage
FROM python:3.10-slim-bullseye AS builder

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set the working directory
WORKDIR /app

# Copy the project files
COPY pyproject.toml .
COPY README.md .
COPY src ./src

# Install dependencies
RUN uv pip install --system .

# Runtime stage
FROM python:3.10-slim-bullseye

WORKDIR /app

# Copy the installed packages from the builder stage
COPY --from=builder /usr/local/lib/python3.10/site-packages /usr/local/lib/python3.10/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY --from=builder /app/src /app/src

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Command to run the MCP server
ENTRYPOINT ["python", "src/xr875_build/server.py"]
