# TradingAgents Web Architecture

## 系统架构图

```
┌─────────────────────────────────────────────────────────────┐
│                        浏览器 (Browser)                      │
│  ┌────────────────────────────────────────────────────────┐ │
│  │            React SPA (localhost:3000)                  │ │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────────────┐ │ │
│  │  │   MUI    │  │  Redux   │  │      i18next         │ │ │
│  │  │Components│  │  Store   │  │  (中文/English)       │ │ │
│  │  └──────────┘  └──────────┘  └──────────────────────┘ │ │
│  │                                                        │ │
│  │  ┌────────────────────────────────────────────────┐   │ │
│  │  │          Components                            │   │ │
│  │  │  • AnalysisForm  - 提交分析任务               │   │ │
│  │  │  • AnalysisView  - 实时进度显示               │   │ │
│  │  │  • HistoryList   - 历史记录列表               │   │ │
│  │  └────────────────────────────────────────────────┘   │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                        │                    ▲
                        │ HTTP REST API      │ WebSocket
                        │ (Axios)            │ (ws://)
                        ▼                    │
┌─────────────────────────────────────────────────────────────┐
│              Node.js Backend (localhost:3001)                │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                   Express Server                       │ │
│  │  ┌──────────────────────┐  ┌──────────────────────┐   │ │
│  │  │   REST API Routes    │  │  WebSocket Server    │   │ │
│  │  │  /api/analysis/start │  │  (ws library)        │   │ │
│  │  │  /api/analysis/:id   │  │  实时推送日志          │   │ │
│  │  │  /api/analysis       │  └──────────────────────┘   │ │
│  │  └──────────────────────┘                             │ │
│  │                                                        │ │
│  │  ┌────────────────────────────────────────────────┐   │ │
│  │  │              Services Layer                    │   │ │
│  │  │  • python.ts     - 调用Python CLI             │   │ │
│  │  │  • websocket.ts  - WebSocket广播              │   │ │
│  │  └────────────────────────────────────────────────┘   │ │
│  │                                                        │ │
│  │  ┌────────────────────────────────────────────────┐   │ │
│  │  │           Prisma ORM (db.ts)                   │   │ │
│  │  └────────────────────────────────────────────────┘   │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
                   ┌──────────────────────┐
                   │   SQLite Database    │
                   │                      │
                   │  • Analysis (任务)   │
                   │  • Log (日志)        │
                   └──────────────────────┘
                              ▲
                              │ spawn()
                              │
┌─────────────────────────────────────────────────────────────┐
│                    Python CLI (main.py)                      │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              TradingAgents Framework                   │ │
│  │                                                        │ │
│  │  ┌──────────────────────────────────────────────┐     │ │
│  │  │         Multi-Agent System                   │     │ │
│  │  │  • Analyst Team                              │     │ │
│  │  │  • Research Team                             │     │ │
│  │  │  • Trading Team                              │     │ │
│  │  │  • Risk Management                           │     │ │
│  │  └──────────────────────────────────────────────┘     │ │
│  │                                                        │ │
│  │  Output: JSON Events (stdout)                         │ │
│  │  {"type": "progress", "agent": "...", "message": ...} │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## 数据流图

### 1. 启动分析流程
```
用户输入 (Ticker + Date)
    │
    ▼
AnalysisForm.tsx
    │ dispatch(startAnalysis)
    ▼
Redux Store
    │
    ▼
API Call (POST /api/analysis/start)
    │
    ▼
Express Router (analysis.ts)
    │ createAnalysis()
    ▼
Prisma → SQLite
    │ save analysis record
    ▼
runPythonAnalysis() Service
    │ spawn('python', ['main.py', ...])
    ▼
Python CLI 开始执行
```

### 2. 实时进度流程
```
Python CLI
    │ stdout: JSON events
    ▼
Node.js (python.ts)
    │ parse JSON
    ▼
Prisma → SQLite
    │ save log
    ▼
WebSocket Broadcast (websocket.ts)
    │ send to all clients
    ▼
Frontend WebSocket Client
    │ receive event
    ▼
Redux Store
    │ dispatch(addLog)
    ▼
AnalysisView.tsx
    │ re-render
    ▼
UI更新显示新日志
```

### 3. 历史查询流程
```
用户点击历史记录
    │
    ▼
HistoryList.tsx
    │ handleClick(id)
    ▼
API Call (GET /api/analysis/:id)
    │
    ▼
Express Router
    │
    ▼
Prisma Query (include logs)
    │
    ▼
SQLite → 返回数据
    │
    ▼
Response → Frontend
    │
    ▼
Redux Store
    │ setCurrentAnalysis()
    ▼
AnalysisView.tsx
    │ 显示历史分析
    ▼
UI渲染完整分析结果
```

## 技术选型理由

### 前端
| 技术 | 选择理由 |
|------|----------|
| React | 生态成熟，组件化开发 |
| TypeScript | 类型安全，减少错误 |
| MUI | 开箱即用的Material Design组件 |
| Redux Toolkit | 简化状态管理，标准化Redux |
| i18next | 成熟的国际化方案 |
| Vite | 快速的开发服务器和构建 |

### 后端
| 技术 | 选择理由 |
|------|----------|
| Node.js | JavaScript生态，与前端统一 |
| Express | 简单、灵活、生态丰富 |
| TypeScript | 类型安全，与前端一致 |
| Prisma | 类型安全的ORM，自动迁移 |
| SQLite | 轻量级，零配置，适合MVP |
| ws | 标准WebSocket库，轻量高效 |

## 安全考虑

### 已实现
- ✅ TypeScript类型检查防止运行时错误
- ✅ Prisma参数化查询防止SQL注入
- ✅ CORS配置限制跨域访问

### 建议添加（非MVP）
- 🔒 用户认证 (JWT)
- 🔒 API限流 (rate limiting)
- 🔒 输入验证和清理
- 🔒 HTTPS/WSS加密传输
- 🔒 环境变量加密存储

## 性能指标

### 预期性能
- **首次加载**: < 2秒
- **API响应**: < 100ms
- **WebSocket延迟**: < 50ms
- **数据库查询**: < 10ms

### 扩展性
- **并发用户**: 100+ (单实例)
- **WebSocket连接**: 1000+ (ws库支持)
- **数据库**: SQLite支持GB级数据

### 优化建议
1. 添加Redis缓存热点数据
2. WebSocket使用Redis Pub/Sub扩展
3. 数据库迁移到PostgreSQL
4. 添加CDN加速静态资源
5. 使用Nginx反向代理

## 部署架构

### 开发环境
```
localhost:3000 (Frontend Vite Dev Server)
    ↓ proxy
localhost:3001 (Backend Node.js)
    ↓
./dev.db (SQLite)
```

### 生产环境建议
```
                    ┌──────────────┐
Internet ──────────→│    Nginx     │
                    │  (反向代理)   │
                    └──────────────┘
                           │
              ┌────────────┴────────────┐
              ▼                         ▼
    ┌──────────────────┐      ┌──────────────────┐
    │  Frontend        │      │  Backend         │
    │  (Static Files)  │      │  (Node.js)       │
    │  Port: 3000      │      │  Port: 3001      │
    └──────────────────┘      └──────────────────┘
                                      │
                                      ▼
                              ┌──────────────┐
                              │  PostgreSQL  │
                              │  或 SQLite   │
                              └──────────────┘
```

### Docker Compose示例
```yaml
version: '3.8'
services:
  frontend:
    build: ./frontend
    ports:
      - "3000:80"
  
  backend:
    build: ./backend
    ports:
      - "3001:3001"
    environment:
      - DATABASE_URL=postgresql://...
    depends_on:
      - db
  
  db:
    image: postgres:15
    volumes:
      - db_data:/var/lib/postgresql/data
```

## 监控和日志

### 建议添加
1. **应用监控**: PM2, New Relic
2. **日志聚合**: Winston, ELK Stack
3. **错误追踪**: Sentry
4. **性能分析**: Lighthouse, Web Vitals
5. **健康检查**: `/health` endpoint

## 总结

本架构采用现代化的全栈TypeScript方案，前后端分离，通过RESTful API和WebSocket实现数据交互和实时通信。使用轻量级的SQLite数据库适合MVP快速迭代，后期可平滑升级到PostgreSQL。整体设计遵循KISS原则，代码清晰，易于维护和扩展。

---

**Created**: 2026-01-14  
**Version**: MVP v0.1.0
