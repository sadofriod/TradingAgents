# Python CLI JSON输出集成文档

## 概述

TradingAgents CLI现在支持JSON输出模式，用于与Web界面无缝集成。当启用JSON模式时，CLI会将所有事件以JSON格式输出到stdout，供Node.js后端实时解析和推送到Web前端。

## 使用方法

### 命令行参数

```bash
# JSON模式 + 命令行参数
python -m cli.main analyze --json --ticker NVDA --date 2024-05-10

# 或使用快捷方式
python cli/main.py analyze --json --ticker SPY --date 2024-01-15
```

### 参数说明

- `--json`: 启用JSON输出模式
- `--ticker <SYMBOL>`: 股票代码（例如：NVDA, SPY, AAPL）
- `--date <YYYY-MM-DD>`: 分析日期

## JSON事件格式

所有事件都遵循统一的JSON格式：

```json
{
  "timestamp": "2024-01-15T10:30:45.123Z",
  "type": "event_type",
  "agent": "Agent Name",  // 可选
  "data": {
    // 事件特定数据
  }
}
```

## 事件类型

### 1. init - 初始化事件

分析开始时发送，包含配置信息。

```json
{
  "timestamp": "2024-01-15T10:30:00.000Z",
  "type": "init",
  "data": {
    "ticker": "NVDA",
    "date": "2024-05-10",
    "config": {
      "analysts": ["market", "social", "news", "fundamentals"],
      "research_depth": 1,
      "llm_provider": "openai"
    }
  }
}
```

### 2. status - 状态更新事件

智能体状态变化时发送。

```json
{
  "timestamp": "2024-01-15T10:30:05.123Z",
  "type": "status",
  "data": {
    "agent": "Market Analyst",
    "status": "in_progress"  // pending, in_progress, completed, error
  }
}
```

**状态值：**
- `pending`: 等待执行
- `in_progress`: 正在执行
- `completed`: 执行完成
- `error`: 执行出错

### 3. log - 日志事件

系统日志和智能体推理过程。

```json
{
  "timestamp": "2024-01-15T10:30:10.456Z",
  "type": "log",
  "agent": "Market Analyst",
  "data": {
    "type": "Reasoning",  // System, Reasoning, Tool Call
    "message": "Analyzing market data for NVDA..."
  }
}
```

### 4. tool_call - 工具调用事件

智能体调用工具时发送。

```json
{
  "timestamp": "2024-01-15T10:30:15.789Z",
  "type": "tool_call",
  "agent": "Market Analyst",
  "data": {
    "tool": "get_stock_price",
    "args": {
      "ticker": "NVDA",
      "date": "2024-05-10"
    }
  }
}
```

### 5. report - 报告章节事件

生成报告章节时发送。

```json
{
  "timestamp": "2024-01-15T10:30:20.012Z",
  "type": "report",
  "data": {
    "section": "market_report",
    "content": "## Market Analysis\n\nNVDA stock analysis..."
  }
}
```

**报告章节名称：**
- `market_report`: 市场分析报告
- `sentiment_report`: 情绪分析报告
- `news_report`: 新闻分析报告
- `fundamentals_report`: 基本面分析报告
- `investment_plan`: 投资计划
- `trader_investment_plan`: 交易计划
- `final_trade_decision`: 最终交易决策

### 6. progress - 进度消息

通用进度更新消息。

```json
{
  "timestamp": "2024-01-15T10:30:25.345Z",
  "type": "progress",
  "agent": "Research Manager",
  "data": {
    "message": "Evaluating bull and bear arguments..."
  }
}
```

### 7. complete - 完成事件

分析完成时发送。

```json
{
  "timestamp": "2024-01-15T10:35:00.000Z",
  "type": "complete",
  "data": {
    "result": "Analysis completed successfully"
  }
}
```

### 8. error - 错误事件

发生错误时发送。

```json
{
  "timestamp": "2024-01-15T10:30:30.678Z",
  "type": "error",
  "agent": "Market Analyst",
  "data": {
    "message": "Failed to fetch stock data: API rate limit exceeded"
  }
}
```

## 智能体名称

系统中的智能体名称标准化如下：

### 分析师团队 (Analyst Team)
- `Market Analyst` - 市场分析师
- `Social Analyst` - 社交情绪分析师
- `News Analyst` - 新闻分析师
- `Fundamentals Analyst` - 基本面分析师

### 研究团队 (Research Team)
- `Bull Researcher` - 看涨研究员
- `Bear Researcher` - 看跌研究员
- `Research Manager` - 研究经理

### 交易团队 (Trading Team)
- `Trader` - 交易员

### 风险管理团队 (Risk Management Team)
- `Risky Analyst` - 激进分析师
- `Neutral Analyst` - 中性分析师
- `Safe Analyst` - 保守分析师

### 投资组合管理团队 (Portfolio Management Team)
- `Portfolio Manager` - 投资组合经理

## Node.js后端集成示例

```typescript
import { spawn } from 'child_process';

export async function runPythonAnalysis(analysisId: string, ticker: string, date: string) {
  const python = spawn('python', [
    '-m', 'cli.main', 'analyze',
    '--json',
    '--ticker', ticker,
    '--date', date
  ]);

  python.stdout.on('data', (data) => {
    const output = data.toString();
    const lines = output.split('\n').filter(Boolean);

    for (const line of lines) {
      try {
        const event = JSON.parse(line);
        
        // 保存到数据库
        await prisma.log.create({
          data: {
            analysisId,
            type: event.type,
            agent: event.agent || null,
            message: JSON.stringify(event.data)
          }
        });

        // 通过WebSocket广播
        broadcast({ analysisId, event });
        
      } catch (error) {
        console.error('JSON parse error:', error);
      }
    }
  });

  python.on('close', (code) => {
    const status = code === 0 ? 'completed' : 'failed';
    // 更新分析状态
  });
}
```

## 测试

使用提供的测试脚本验证JSON输出：

```bash
python test_json_output.py
```

测试脚本会：
1. 启动CLI的JSON模式
2. 解析所有JSON事件
3. 统计事件类型和数量
4. 验证JSON格式正确性

## 故障排查

### JSON解析错误

如果遇到JSON解析错误：

1. **检查Python输出**：确保stdout只包含JSON，没有其他调试信息
2. **验证JSON格式**：每行应该是一个完整的JSON对象
3. **处理换行符**：确保消息内容中的换行符被正确转义

### 事件丢失

如果发现某些事件没有被捕获：

1. **检查缓冲**：确保stdout使用`flush=True`
2. **验证事件发射**：检查MessageBuffer的方法是否正确调用get_json_emitter()
3. **日志记录**：启用调试日志查看事件流

### 性能问题

如果JSON输出影响性能：

1. **批量处理**：考虑批量发射事件而不是逐个发射
2. **过滤事件**：只发射必要的事件类型
3. **异步处理**：在Node.js端使用异步处理JSON事件

## 最佳实践

### Python CLI端

1. **使用flush=True**：确保JSON立即输出
   ```python
   print(json.dumps(event), flush=True)
   ```

2. **错误处理**：捕获JSON序列化错误
   ```python
   try:
       print(json.dumps(event), flush=True)
   except Exception as e:
       print(json.dumps({"type": "error", "data": {"message": str(e)}}), flush=True)
   ```

3. **避免混合输出**：JSON模式下不输出其他内容到stdout

### Node.js后端

1. **逐行解析**：按行读取stdout并解析JSON
2. **错误容忍**：跳过无法解析的行，继续处理
3. **超时处理**：设置合理的超时时间
4. **日志记录**：记录所有事件用于调试

### 前端

1. **实时更新**：使用WebSocket接收实时事件
2. **状态管理**：使用Redux管理智能体状态
3. **错误显示**：友好地显示错误消息给用户
4. **进度条**：根据状态事件显示进度

## 示例工作流

```
1. Web前端 → 用户提交分析请求
2. Node.js后端 → spawn Python CLI (--json模式)
3. Python CLI → 输出init事件
4. Python CLI → 输出status事件 (Market Analyst: in_progress)
5. Python CLI → 输出log事件 (分析过程)
6. Python CLI → 输出tool_call事件 (调用API)
7. Python CLI → 输出report事件 (market_report)
8. Python CLI → 输出status事件 (Market Analyst: completed)
9. ... (重复3-8 for 其他智能体)
10. Python CLI → 输出complete事件
11. Node.js后端 → 更新数据库，关闭连接
12. Web前端 → 显示完整结果
```

## 更新日志

### v0.1.0 (2026-01-14)
- ✅ 初始实现JSON输出模式
- ✅ 支持所有事件类型
- ✅ 命令行参数支持
- ✅ MessageBuffer集成
- ✅ 测试脚本

---

**相关文档：**
- [Web接口文档](../web/README.md)
- [后端集成指南](../web/backend/README.md)
- [CLI使用指南](./README.md)
