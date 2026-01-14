# TradingAgents Web - Quick Reference

## 🚀 快速启动

```bash
# 一键安装
cd web && ./setup.sh

# 启动开发环境（需要两个终端）
Terminal 1: cd web/backend && npm run dev
Terminal 2: cd web/frontend && npm run dev

# 访问应用
http://localhost:3000
```

## 📁 项目结构速查

```
web/
├── backend/           # Node.js + Express + TypeScript
│   ├── src/
│   │   ├── index.ts           # 入口文件
│   │   ├── routes/            # API路由
│   │   └── services/          # 业务逻辑
│   └── prisma/schema.prisma   # 数据库Schema
│
└── frontend/          # React + MUI + Redux
    └── src/
        ├── App.tsx            # 主应用
        ├── components/        # UI组件
        ├── store/             # Redux状态
        └── services/          # API调用
```

## 🔌 API速查

```bash
# 启动分析
curl -X POST http://localhost:3001/api/analysis/start \
  -H "Content-Type: application/json" \
  -d '{"ticker":"NVDA","date":"2024-05-10"}'

# 查询分析
curl http://localhost:3001/api/analysis/{id}

# 历史列表
curl http://localhost:3001/api/analysis
```

## 🗄️ 数据库操作

```bash
# 生成Prisma客户端
cd web/backend && npm run prisma:generate

# 运行迁移
npm run prisma:migrate

# 打开可视化工具
npx prisma studio

# 重置数据库
rm dev.db && npm run prisma:migrate
```

## 🌐 国际化

```typescript
// 使用翻译
import { useTranslation } from 'react-i18next';
const { t } = useTranslation();
<h1>{t('title')}</h1>

// 切换语言
i18n.changeLanguage('zh');
```

## 🔧 常用命令

### 后端
```bash
npm run dev          # 开发模式（热重载）
npm run build        # 生产构建
npm start            # 生产运行
npm run prisma:studio # 数据库管理界面
```

### 前端
```bash
npm run dev          # 开发服务器 (Vite)
npm run build        # 生产构建
npm run preview      # 预览生产构建
```

## 🐛 故障排查

### 端口被占用
```bash
# 查看端口占用
lsof -i :3000
lsof -i :3001

# 杀死进程
kill -9 <PID>
```

### WebSocket连接失败
```bash
# 测试WebSocket
wscat -c ws://localhost:3001

# 检查防火墙
# macOS: 系统偏好设置 -> 安全性与隐私 -> 防火墙
```

### 数据库错误
```bash
# 重新生成Schema
cd web/backend
rm -rf node_modules/.prisma
npm run prisma:generate
```

### 依赖问题
```bash
# 清理并重装
rm -rf node_modules package-lock.json
npm install
```

## 📦 技术栈版本

| 技术 | 版本 | 用途 |
|------|------|------|
| Node.js | 20+ | 运行时 |
| React | 18 | UI框架 |
| TypeScript | 5.3+ | 类型系统 |
| MUI | 5.15+ | UI组件 |
| Redux Toolkit | 2.0+ | 状态管理 |
| Prisma | 5.7+ | ORM |
| Express | 4.18+ | Web框架 |
| Vite | 5.0+ | 构建工具 |

## 🎯 核心文件说明

### 后端
- `src/index.ts` - 启动Express服务器，WebSocket服务器
- `src/routes/analysis.ts` - 分析API（启动/查询/历史）
- `src/services/python.ts` - 调用Python CLI
- `src/services/websocket.ts` - WebSocket广播
- `prisma/schema.prisma` - 数据模型定义

### 前端
- `src/App.tsx` - 根组件，布局
- `src/components/AnalysisForm.tsx` - 分析表单
- `src/components/AnalysisView.tsx` - 实时进度显示
- `src/components/HistoryList.tsx` - 历史记录
- `src/store/analysisSlice.ts` - Redux状态管理
- `src/services/api.ts` - API调用封装

## 🔐 环境变量

### 后端 `.env`
```bash
PORT=3001                          # 后端端口
DATABASE_URL="file:./dev.db"      # SQLite路径
PYTHON_CLI_PATH="../../main.py"   # Python CLI路径
```

## 💡 开发技巧

### 添加新API
1. 在 `backend/src/routes/` 添加路由
2. 在 `frontend/src/services/api.ts` 添加调用函数
3. 在组件中使用

### 添加新状态
1. 在 `frontend/src/store/analysisSlice.ts` 添加state
2. 添加reducer actions
3. 在组件中dispatch actions

### 添加新组件
1. 在 `frontend/src/components/` 创建 `.tsx` 文件
2. 使用TypeScript定义Props接口
3. 使用 `useTranslation()` 国际化
4. 使用 `useSelector/useDispatch` 管理状态

## 📊 性能提示

- ✅ Redux只存储必要状态
- ✅ WebSocket自动重连（可添加）
- ✅ SQLite索引优化（可添加）
- ✅ 组件懒加载（可添加）
- ✅ API响应缓存（可添加）

## 🔗 有用链接

- [React文档](https://react.dev)
- [MUI组件](https://mui.com/components/)
- [Redux Toolkit](https://redux-toolkit.js.org/)
- [Prisma文档](https://www.prisma.io/docs)
- [TypeScript手册](https://www.typescriptlang.org/docs/)

## 📞 获取帮助

1. 查看 `web/README.md` 详细文档
2. 查看 `web/IMPLEMENTATION.md` 实施细节
3. 检查浏览器控制台错误
4. 检查终端日志输出
5. 使用Prisma Studio检查数据库

---

**最后更新**: 2026-01-14  
**版本**: MVP v0.1.0
