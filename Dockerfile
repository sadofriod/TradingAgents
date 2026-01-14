# Multi-stage build for smaller image size
# Stage 1: Builder
FROM python:3.13-slim AS builder

# Set working directory
WORKDIR /app

# Set build-time environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies in one layer and clean up
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    git \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Copy only requirements first for better layer caching
COPY requirements.txt .

# Install Python dependencies and clean up in one layer
RUN pip install --no-cache-dir -r requirements.txt \
    && find /usr/local/lib/python3.13/site-packages -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true \
    && find /usr/local/lib/python3.13/site-packages -type d -name "tests" -exec rm -rf {} + 2>/dev/null || true \
    && find /usr/local/lib/python3.13/site-packages -type d -name "test" -exec rm -rf {} + 2>/dev/null || true

# Stage 2: Final runtime image
FROM python:3.13-slim

WORKDIR /app

# Runtime environment variables with memory optimization
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONOPTIMIZE=1 \
    MALLOC_TRIM_THRESHOLD_=100000 \
    MALLOC_MMAP_THRESHOLD_=100000

# Copy only necessary files from builder
COPY --from=builder /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY . .

# Create directories and clean up in one layer
RUN mkdir -p /app/results /app/tradingagents/dataflows/data_cache \
    && chmod -R 755 /app/results /app/tradingagents/dataflows/data_cache \
    && rm -rf /tmp/* /var/tmp/* \
    && find /app -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true

# Environment variables with default values (can be overridden at runtime)
ENV OPENAI_API_KEY="" \
    DEEPSEEK_API_KEY="" \
    ALPHA_VANTAGE_API_KEY="" \
    TRADINGAGENTS_RESULTS_DIR="/app/results" \
    TRADINGAGENTS_DATA_DIR="/app/data" \
    TRADINGAGENTS_DATA_CACHE_DIR="/app/tradingagents/dataflows/data_cache" \
    TRADINGAGENTS_LLM_PROVIDER="openai" \
    TRADINGAGENTS_DEEP_THINK_LLM="deepseek-chat" \
    TRADINGAGENTS_QUICK_THINK_LLM="deepseek-chat" \
    TRADINGAGENTS_BACKEND_URL="https://api.deepseek.com/v1" \
    TRADINGAGENTS_MAX_DEBATE_ROUNDS="1" \
    TRADINGAGENTS_MAX_RISK_DISCUSS_ROUNDS="1" \
    TRADINGAGENTS_MAX_RECUR_LIMIT="100" \
    TRADINGAGENTS_CORE_STOCK_APIS="yfinance" \
    TRADINGAGENTS_TECHNICAL_INDICATORS="yfinance" \
    TRADINGAGENTS_FUNDAMENTAL_DATA="alpha_vantage" \
    TRADINGAGENTS_NEWS_DATA="alpha_vantage"

# Expose port for potential web interface
EXPOSE 8000

# Default command: run CLI
CMD ["python", "-m", "cli.main"]
