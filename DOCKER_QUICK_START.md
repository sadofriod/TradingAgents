# Docker 快速参考

## 一键启动

```bash
# 复制环境变量模板
cp .env.example.docker .env

# 编辑.env文件，添加API密钥
vim .env

# 启动所有服务
./docker-start.sh up
```

访问: http://localhost:3000

## 常用命令

```bash
# 启动
./docker-start.sh up

# 停止
./docker-start.sh down

# 重启
./docker-start.sh restart

# 查看日志
./docker-start.sh logs

# 查看状态
./docker-start.sh status

# 重新构建
./docker-start.sh rebuild

# 清理所有数据
./docker-start.sh clean
```

## 服务端口

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:3001/api
- **WebSocket**: ws://localhost:3001

## 日志查看

```bash
# 所有服务
docker-compose logs -f

# 特定服务
docker-compose logs -f frontend
docker-compose logs -f backend
docker-compose logs -f tradingagents
```

## 故障排查

```bash
# 检查服务状态
docker-compose ps

# 检查网络
docker network inspect tradingagents-network

# 重启单个服务
docker-compose restart backend

# 进入容器
docker-compose exec backend sh
docker-compose exec frontend sh
```

## 数据备份

```bash
# 备份数据库
docker cp tradingagents-backend:/app/data/dev.db ./backup.db

# 恢复数据库
docker cp ./backup.db tradingagents-backend:/app/data/dev.db
docker-compose restart backend
```

## 完整文档

详见: [DOCKER_DEPLOYMENT.md](DOCKER_DEPLOYMENT.md)
