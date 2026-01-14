# TradingAgents Docker 部署指南

## 概述

使用Docker Compose一键部署完整的TradingAgents应用栈，包括：
- 🐍 Python CLI（分析引擎）
- 🔧 Node.js Backend（API服务）
- 🎨 React Frontend（Web界面）

## 快速开始

### 1. 前置要求

确保已安装：
- Docker Desktop (20.10+)
- Docker Compose (1.29+)

验证安装：
```bash
docker --version
docker-compose --version
```

### 2. 配置环境变量

复制环境变量模板：
```bash
cp .env.example .env
```

编辑`.env`文件，添加必需的API密钥：
```bash
# 必需
OPENAI_API_KEY=sk-...

# 可选
DEEPSEEK_API_KEY=...
ALPHA_VANTAGE_API_KEY=...
```

### 3. 一键启动

使用启动脚本：
```bash
./docker-start.sh up
```

或直接使用docker-compose：
```bash
docker-compose up -d
```

### 4. 访问应用

启动成功后，访问：
- **Web界面**: http://localhost:3000
- **API文档**: http://localhost:3001/api

## 详细说明

### 服务架构

```
┌─────────────────────────────────────────────────────────────┐
│                     Docker Compose Stack                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌────────────────┐  ┌──────────────┐  ┌───────────────┐  │
│  │   Frontend     │  │   Backend    │  │  Python CLI   │  │
│  │   (Nginx)      │  │  (Node.js)   │  │  (Core)       │  │
│  │   Port: 3000   │  │  Port: 3001  │  │               │  │
│  └────────┬───────┘  └──────┬───────┘  └───────┬───────┘  │
│           │                  │                  │          │
│           │   Proxy /api     │   spawn()        │          │
│           └─────────────────>│──────────────────>│          │
│                              │                  │          │
│                              │                  │          │
│                    ┌─────────▼──────────┐       │          │
│                    │   SQLite Database  │       │          │
│                    │   (backend-data)   │       │          │
│                    └────────────────────┘       │          │
│                                                             │
│  Network: tradingagents-network                            │
└─────────────────────────────────────────────────────────────┘
```

### 服务详情

#### 1. Python CLI Service (`tradingagents`)
- **镜像**: tradingagents:latest
- **功能**: 核心分析引擎
- **资源**: 2GB内存，2个CPU核心
- **数据卷**: 
  - `./results` - 分析结果
  - `./data` - 数据缓存
  - `tradingagents-cache` - 内部缓存

#### 2. Backend Service (`backend`)
- **镜像**: tradingagents-backend:latest
- **端口**: 3001
- **功能**: REST API + WebSocket
- **数据卷**: 
  - `backend-data` - SQLite数据库
  - `python-cli` - 共享Python CLI访问

#### 3. Frontend Service (`frontend`)
- **镜像**: tradingagents-frontend:latest
- **端口**: 3000 → 80
- **功能**: React SPA + Nginx
- **特性**: Gzip压缩、API代理、WebSocket支持

## 常用命令

### 启动和停止

```bash
# 启动所有服务
./docker-start.sh up
# 或
docker-compose up -d

# 停止所有服务
./docker-start.sh down
# 或
docker-compose down

# 重启所有服务
./docker-start.sh restart
# 或
docker-compose restart
```

### 查看日志

```bash
# 所有服务日志
./docker-start.sh logs

# 特定服务日志
docker-compose logs -f frontend
docker-compose logs -f backend
docker-compose logs -f tradingagents

# 实时跟踪日志
docker-compose logs -f --tail=100
```

### 服务管理

```bash
# 查看服务状态
./docker-start.sh status
# 或
docker-compose ps

# 重新构建镜像
./docker-start.sh build
# 或
docker-compose build --no-cache

# 重新构建并启动
./docker-start.sh rebuild
```

### 数据管理

```bash
# 查看数据卷
docker volume ls | grep tradingagents

# 清理所有数据（谨慎使用）
./docker-start.sh clean

# 备份数据库
docker cp tradingagents-backend:/app/data/dev.db ./backup-$(date +%Y%m%d).db

# 恢复数据库
docker cp ./backup.db tradingagents-backend:/app/data/dev.db
docker-compose restart backend
```

## 故障排查

### 服务启动失败

**问题**: Backend无法启动
```bash
# 检查日志
docker-compose logs backend

# 常见原因：
# 1. 数据库未初始化
docker-compose exec backend npx prisma migrate deploy

# 2. 端口被占用
lsof -i :3001
```

**问题**: Frontend无法访问
```bash
# 检查nginx配置
docker-compose exec frontend cat /etc/nginx/conf.d/default.conf

# 检查后端连接
docker-compose exec frontend wget -O- http://backend:3001/api/analysis
```

### 网络问题

```bash
# 检查网络
docker network ls | grep tradingagents
docker network inspect tradingagents-network

# 重建网络
docker-compose down
docker network prune
docker-compose up -d
```

### 数据持久化问题

```bash
# 检查数据卷
docker volume inspect tradingagents_backend-data

# 查看数据库内容
docker-compose exec backend sh
cd /app/data
ls -lh
```

### 构建问题

```bash
# 清理构建缓存
docker builder prune -a

# 完全重建
docker-compose down -v
docker system prune -a -f
docker-compose build --no-cache
docker-compose up -d
```

## 性能优化

### 资源限制

在`docker-compose.yml`中调整资源限制：

```yaml
deploy:
  resources:
    limits:
      memory: 2G      # 根据需要调整
      cpus: '2.0'
    reservations:
      memory: 512M
      cpus: '0.5'
```

### 日志管理

日志自动轮转配置（已默认配置）：
```yaml
logging:
  driver: "json-file"
  options:
    max-size: "10m"  # 单个日志文件最大10MB
    max-file: "3"    # 保留最近3个文件
```

### 缓存优化

```bash
# 查看镜像大小
docker images | grep tradingagents

# 清理未使用的镜像
docker image prune -a
```

## 生产环境部署

### 1. 使用生产环境变量

创建`.env.production`：
```bash
NODE_ENV=production
OPENAI_API_KEY=sk-...
# 其他生产配置
```

加载生产配置：
```bash
docker-compose --env-file .env.production up -d
```

### 2. 启用HTTPS

添加Nginx SSL配置：
```nginx
server {
    listen 443 ssl http2;
    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;
    # ... 其他配置
}
```

### 3. 使用外部数据库

修改`docker-compose.yml`添加PostgreSQL：
```yaml
services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: tradingagents
      POSTGRES_USER: tradingagents
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres-data:/var/lib/postgresql/data

  backend:
    environment:
      - DATABASE_URL=postgresql://tradingagents:${DB_PASSWORD}@postgres:5432/tradingagents
```

### 4. 反向代理

使用Traefik或Nginx作为反向代理：
```yaml
services:
  traefik:
    image: traefik:v2.10
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
      - ./traefik.yml:/etc/traefik/traefik.yml
```

## 监控和维护

### 健康检查

服务自动健康检查（已配置）：
```yaml
healthcheck:
  test: ["CMD", "wget", "--spider", "http://localhost:3001/api/analysis"]
  interval: 30s
  timeout: 10s
  retries: 3
```

查看健康状态：
```bash
docker-compose ps
# healthy/unhealthy状态会显示在STATUS列
```

### 资源监控

```bash
# 查看资源使用
docker stats

# 持续监控
watch -n 2 docker stats --no-stream
```

### 自动重启

服务配置了自动重启（已默认配置）：
```yaml
restart: unless-stopped
```

## 升级和更新

### 更新应用

```bash
# 1. 拉取最新代码
git pull

# 2. 重新构建镜像
docker-compose build

# 3. 重启服务
docker-compose up -d

# 4. 清理旧镜像
docker image prune
```

### 数据库迁移

```bash
# 运行Prisma迁移
docker-compose exec backend npx prisma migrate deploy

# 检查迁移状态
docker-compose exec backend npx prisma migrate status
```

## 开发模式

### 本地开发与Docker混合

```bash
# 只启动数据库
docker-compose up -d postgres

# 本地运行backend
cd web/backend
npm run dev

# 本地运行frontend
cd web/frontend
npm run dev
```

### 挂载本地代码（热重载）

修改`docker-compose.yml`：
```yaml
services:
  backend:
    volumes:
      - ./web/backend/src:/app/src
    command: npm run dev
```

## 安全最佳实践

### 1. 环境变量安全

```bash
# 不要提交.env到Git
echo ".env" >> .gitignore

# 使用Docker secrets（生产环境）
docker secret create openai_key openai.key
```

### 2. 网络隔离

```yaml
networks:
  tradingagents-network:
    driver: bridge
    internal: false  # 设为true隔离外网
```

### 3. 只读挂载

```yaml
volumes:
  - ./config:/app/config:ro  # 只读挂载
```

## 总结

通过Docker Compose，您可以：
- ✅ 一键启动完整应用栈
- ✅ 统一管理所有服务
- ✅ 自动处理服务依赖
- ✅ 简化开发和生产部署
- ✅ 确保环境一致性

## 相关文档

- [Web接口文档](web/README.md)
- [Python CLI文档](cli/JSON_OUTPUT.md)
- [架构设计](web/ARCHITECTURE.md)

---

**更新日期**: 2026-01-14  
**版本**: v1.0.0
