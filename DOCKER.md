# Docker 使用指南 / Docker Usage Guide

本项目支持使用 Docker 容器化部署，所有配置都可以通过环境变量进行设置。

This project supports Docker containerized deployment, with all configurations available via environment variables.

## 快速开始 / Quick Start

### 方法 1: 使用 Docker Compose (推荐)

1. 创建 `.env` 文件并配置必需的API密钥:

```bash
cp .env.example .env
# 编辑 .env 文件，填入你的API密钥
```

2. 启动容器:

```bash
docker-compose up -d
```

3. 查看日志:

```bash
docker-compose logs -f
```

4. 进入容器交互式CLI:

```bash
docker-compose exec tradingagents python -m cli.main
```

5. 停止容器:

```bash
docker-compose down
```

### 方法 2: 使用 Docker 命令

1. 构建镜像:

```bash
docker build -t tradingagents:latest .
```

2. 运行容器:

```bash
docker run -it --rm \
  -e OPENAI_API_KEY="your_openai_api_key" \
  -e ALPHA_VANTAGE_API_KEY="your_alpha_vantage_api_key" \
  -v $(pwd)/results:/app/results \
  -v $(pwd)/data:/app/data \
  tradingagents:latest
```

## 环境变量配置 / Environment Variables

### 必需的环境变量 / Required Variables

| 变量名 | 说明 | 示例 |
|--------|------|------|
| `OPENAI_API_KEY` | OpenAI API密钥 | `sk-...` |
| `ALPHA_VANTAGE_API_KEY` | Alpha Vantage API密钥 | `YOUR_KEY` |

### 可选的环境变量 / Optional Variables

#### 目录配置 / Directory Configuration

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `TRADINGAGENTS_RESULTS_DIR` | 结果输出目录 | `/app/results` |
| `TRADINGAGENTS_DATA_DIR` | 数据存储目录 | `/app/data` |
| `TRADINGAGENTS_DATA_CACHE_DIR` | 数据缓存目录 | `/app/tradingagents/dataflows/data_cache` |

#### LLM 配置 / LLM Configuration

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `TRADINGAGENTS_LLM_PROVIDER` | LLM提供商 | `openai` |
| `TRADINGAGENTS_DEEP_THINK_LLM` | 深度思考模型 | `o4-mini` |
| `TRADINGAGENTS_QUICK_THINK_LLM` | 快速思考模型 | `gpt-4o-mini` |
| `TRADINGAGENTS_BACKEND_URL` | API后端URL | `https://api.openai.com/v1` |

#### 讨论设置 / Discussion Settings

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `TRADINGAGENTS_MAX_DEBATE_ROUNDS` | 最大辩论轮数 | `1` |
| `TRADINGAGENTS_MAX_RISK_DISCUSS_ROUNDS` | 最大风险讨论轮数 | `1` |
| `TRADINGAGENTS_MAX_RECUR_LIMIT` | 最大递归限制 | `100` |

#### 数据供应商配置 / Data Vendor Configuration

| 变量名 | 说明 | 可选值 | 默认值 |
|--------|------|--------|--------|
| `TRADINGAGENTS_CORE_STOCK_APIS` | 核心股票数据API | `yfinance`, `alpha_vantage`, `local` | `yfinance` |
| `TRADINGAGENTS_TECHNICAL_INDICATORS` | 技术指标数据 | `yfinance`, `alpha_vantage`, `local` | `yfinance` |
| `TRADINGAGENTS_FUNDAMENTAL_DATA` | 基本面数据 | `openai`, `alpha_vantage`, `local` | `alpha_vantage` |
| `TRADINGAGENTS_NEWS_DATA` | 新闻数据 | `openai`, `alpha_vantage`, `google`, `local` | `alpha_vantage` |

## 使用示例 / Usage Examples

### 示例 1: 使用自定义模型

```bash
docker run -it --rm \
  -e OPENAI_API_KEY="sk-..." \
  -e ALPHA_VANTAGE_API_KEY="YOUR_KEY" \
  -e TRADINGAGENTS_DEEP_THINK_LLM="gpt-4o" \
  -e TRADINGAGENTS_QUICK_THINK_LLM="gpt-4o-mini" \
  -v $(pwd)/results:/app/results \
  tradingagents:latest
```

### 示例 2: 增加辩论轮数

```bash
docker run -it --rm \
  -e OPENAI_API_KEY="sk-..." \
  -e ALPHA_VANTAGE_API_KEY="YOUR_KEY" \
  -e TRADINGAGENTS_MAX_DEBATE_ROUNDS="3" \
  -e TRADINGAGENTS_MAX_RISK_DISCUSS_ROUNDS="2" \
  -v $(pwd)/results:/app/results \
  tradingagents:latest
```

### 示例 3: 使用不同的数据供应商

```bash
docker run -it --rm \
  -e OPENAI_API_KEY="sk-..." \
  -e ALPHA_VANTAGE_API_KEY="YOUR_KEY" \
  -e TRADINGAGENTS_CORE_STOCK_APIS="alpha_vantage" \
  -e TRADINGAGENTS_NEWS_DATA="openai" \
  -v $(pwd)/results:/app/results \
  tradingagents:latest
```

### 示例 4: 在 docker-compose 中使用

创建或编辑 `.env` 文件:

```env
OPENAI_API_KEY=sk-...
ALPHA_VANTAGE_API_KEY=YOUR_KEY
TRADINGAGENTS_DEEP_THINK_LLM=gpt-4o
TRADINGAGENTS_MAX_DEBATE_ROUNDS=3
```

然后运行:

```bash
docker-compose up -d
```

## 运行 Python 脚本 / Running Python Scripts

如果你想运行自己的Python脚本而不是CLI，可以覆盖默认命令:

```bash
docker run -it --rm \
  -e OPENAI_API_KEY="sk-..." \
  -e ALPHA_VANTAGE_API_KEY="YOUR_KEY" \
  -v $(pwd)/results:/app/results \
  -v $(pwd)/main.py:/app/main.py \
  tradingagents:latest \
  python main.py
```

或在 docker-compose.yml 中修改:

```yaml
services:
  tradingagents:
    # ... 其他配置 ...
    command: python main.py
```

## 数据持久化 / Data Persistence

容器使用以下卷挂载来持久化数据:

- `./results:/app/results` - 存储交易结果和报告
- `./data:/app/data` - 存储原始数据
- `tradingagents-cache` - 缓存数据（Docker命名卷）

## 故障排查 / Troubleshooting

### 1. 权限问题

如果遇到文件权限问题，确保挂载的目录有正确的权限:

```bash
mkdir -p results data
chmod -R 777 results data
```

### 2. API密钥未设置

如果看到API密钥相关的错误，确保环境变量已正确设置:

```bash
docker exec tradingagents env | grep API_KEY
```

### 3. 内存不足

如果容器因内存不足而崩溃，可以增加Docker的内存限制:

```bash
docker run -it --rm \
  --memory="4g" \
  -e OPENAI_API_KEY="sk-..." \
  -e ALPHA_VANTAGE_API_KEY="YOUR_KEY" \
  tradingagents:latest
```

或在 docker-compose.yml 中:

```yaml
services:
  tradingagents:
    # ... 其他配置 ...
    deploy:
      resources:
        limits:
          memory: 4G
```

## 注意事项 / Notes

1. 首次运行时，容器会下载必要的数据，可能需要一些时间
2. 建议在生产环境中使用 Docker Compose 进行部署
3. 定期备份 `results` 和 `data` 目录
4. 确保API密钥的安全性，不要将其提交到版本控制系统

## 更多信息 / More Information

- [TradingAgents GitHub](https://github.com/TauricResearch/TradingAgents)
- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
