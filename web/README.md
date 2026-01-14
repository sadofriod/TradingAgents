# TradingAgents Web Interface

一个基于React + TypeScript + Node.js的交互式SPA Web界面，用于TradingAgents多智能体交易框架。

## 技术栈

### 前端
- **React 18** - UI框架
- **TypeScript** - 类型安全
- **Material-UI (MUI)** - UI组件库
- **Redux Toolkit** - 状态管理
- **i18next** - 国际化支持
- **Vite** - 构建工具

### 后端
- **Node.js** - 运行时环境
- **Express** - Web框架
- **TypeScript** - 类型安全
- **Prisma** - ORM
- **SQLite** - 数据库
- **WebSocket** - 实时通信

## 功能特性

✅ **MVP核心功能**
- 提交分析任务（股票代码 + 日期）
- 实时显示分析进度
- 查看历史分析记录
- 持久化存储（SQLite）

✅ **实时更新**
- WebSocket实时推送分析日志
- 自动更新分析状态

✅ **国际化支持**
- 中文/英文界面切换
- i18next集成

✅ **响应式设计**
- Material-UI组件
- 移动端支持

## 项目结构

```
web/
├── backend/                 # Node.js后端
│   ├── prisma/             # 数据库Schema
│   │   └── schema.prisma
│   ├── src/
│   │   ├── index.ts        # 入口文件
│   │   ├── db.ts           # Prisma客户端
│   │   ├── routes/         # API路由
│   │   │   └── analysis.ts
│   │   └── services/       # 业务逻辑
│   │       ├── python.ts   # Python调用
│   │       └── websocket.ts # WebSocket
│   ├── package.json
│   └── tsconfig.json
│
└── frontend/               # React前端
    ├── src/
    │   ├── components/     # React组件
    │   │   ├── AnalysisForm.tsx
    │   │   ├── AnalysisView.tsx
    │   │   └── HistoryList.tsx
    │   ├── store/          # Redux状态
    │   │   ├── index.ts
    │   │   └── analysisSlice.ts
    │   ├── services/       # API服务
    │   │   └── api.ts
    │   ├── i18n/          # 国际化
    │   │   └── index.ts
    │   ├── App.tsx         # 主应用
    │   ├── main.tsx        # 入口
    │   └── theme.ts        # MUI主题
    ├── package.json
    ├── tsconfig.json
    └── vite.config.ts
```

## 快速开始

### 1. 安装依赖

```bash
# 后端
cd web/backend
npm install

# 前端
cd web/frontend
npm install
```

### 2. 配置环境变量

```bash
# 后端 .env
cd web/backend
cp .env.example .env
```

编辑 `.env`:
```
PORT=3001
DATABASE_URL="file:./dev.db"
PYTHON_CLI_PATH="../../main.py"
```

### 3. 初始化数据库

```bash
cd web/backend
npm run prisma:generate
npm run prisma:migrate
```

### 4. 启动服务

```bash
# 终端1: 启动后端
cd web/backend
npm run dev

# 终端2: 启动前端
cd web/frontend
npm run dev
```

### 5. 访问应用

打开浏览器访问: http://localhost:3000

## API接口

### 启动分析
```http
POST /api/analysis/start
Content-Type: application/json

{
  "ticker": "NVDA",
  "date": "2024-05-10"
}
```

### 获取分析详情
```http
GET /api/analysis/:id
```

### 获取历史记录
```http
GET /api/analysis
```

## WebSocket事件

客户端连接: `ws://localhost:3001`

### 服务端推送
```json
{
  "analysisId": "uuid",
  "event": {
    "type": "log|complete",
    "agent": "Market Analyst",
    "message": "Analyzing...",
    "status": "completed"
  }
}
```

## 数据库Schema

```prisma
model Analysis {
  id          String   @id @default(uuid())
  ticker      String
  date        String
  status      String   @default("pending")
  result      String?
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt
  logs        Log[]
}

model Log {
  id         String   @id @default(uuid())
  analysisId String
  timestamp  DateTime @default(now())
  type       String
  agent      String?
  message    String
  analysis   Analysis @relation(...)
}
```

## Python集成

后端通过`child_process.spawn()`调用Python CLI:

```typescript
const python = spawn('python', [
  pythonPath, 
  '--ticker', ticker, 
  '--date', date, 
  '--json'
]);
```

### Python输出格式

Python CLI需要输出JSON格式的事件:

```json
{
  "type": "progress",
  "agent": "Market Analyst",
  "message": "Analyzing market data..."
}
```

## 国际化

### 切换语言

```typescript
import { useTranslation } from 'react-i18next';

function Component() {
  const { t, i18n } = useTranslation();
  
  // 切换语言
  i18n.changeLanguage('zh');
  
  // 使用翻译
  return <h1>{t('title')}</h1>;
}
```

### 添加翻译

编辑 `frontend/src/i18n/index.ts`:

```typescript
const resources = {
  en: { translation: { key: 'value' } },
  zh: { translation: { key: '值' } }
};
```

## 部署

### 生产构建

```bash
# 前端
cd web/frontend
npm run build

# 后端
cd web/backend
npm run build
npm start
```

### Docker部署

```dockerfile
# Dockerfile示例
FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --production
COPY dist ./dist
CMD ["node", "dist/index.js"]
```

## MVP验证目标

1. ✅ **核心功能** - 提交分析、查看进度、历史记录
2. ✅ **实时性** - WebSocket实时更新
3. ✅ **数据持久化** - SQLite + Prisma
4. ✅ **国际化** - 中英文支持
5. ✅ **TypeScript** - 全栈类型安全

## 开发指南

### 添加新API

1. 在 `backend/src/routes/` 添加路由
2. 在 `frontend/src/services/api.ts` 添加API调用
3. 在 `frontend/src/store/` 更新状态管理

### 添加新组件

1. 在 `frontend/src/components/` 创建组件
2. 使用TypeScript类型定义props
3. 使用i18next进行国际化
4. 使用Redux进行状态管理

## 故障排查

### 后端启动失败

```bash
# 检查端口占用
lsof -i :3001

# 重新生成Prisma客户端
npm run prisma:generate
```

### WebSocket连接失败

检查防火墙设置，确保3001端口开放。

### 数据库错误

```bash
# 重置数据库
rm dev.db
npm run prisma:migrate
```

## 最小实现原则

本项目遵循MVP思维，只实现核心必需功能：

- ❌ 不实现：用户认证、复杂图表、高级配置
- ✅ 只实现：基础CRUD、实时更新、简单UI

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License - 详见 [LICENSE](../../LICENSE)
