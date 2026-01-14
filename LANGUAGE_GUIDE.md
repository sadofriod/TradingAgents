# Quick Start: Using TradingAgents in Chinese (中文使用快速指南)

## English Instructions

### How to Use TradingAgents in Chinese

1. **Set Language via Environment Variable:**
   ```bash
   export TRADINGAGENTS_LANGUAGE=zh-CN
   tradingagents analyze
   ```

2. **Or Use .env File:**
   ```bash
   # Add this line to your .env file
   TRADINGAGENTS_LANGUAGE=zh-CN
   ```
   Then run:
   ```bash
   tradingagents analyze
   ```

3. **Switch Back to English:**
   ```bash
   export TRADINGAGENTS_LANGUAGE=en
   # or remove/comment out the line in .env
   ```

---

## 中文说明

### 如何使用中文界面

1. **通过环境变量设置语言：**
   ```bash
   export TRADINGAGENTS_LANGUAGE=zh-CN
   tradingagents analyze
   ```

2. **或使用 .env 配置文件：**
   ```bash
   # 在 .env 文件中添加这行
   TRADINGAGENTS_LANGUAGE=zh-CN
   ```
   然后运行：
   ```bash
   tradingagents analyze
   ```

3. **切换回英文：**
   ```bash
   export TRADINGAGENTS_LANGUAGE=en
   # 或在 .env 文件中删除/注释掉该行
   ```

---

## What Gets Translated / 哪些内容会被翻译

### ✅ Translated / 翻译的内容
- User interface text / 用户界面文字
- Menu options / 菜单选项
- Status messages / 状态消息
- Team and agent names / 团队和智能体名称
- Report titles / 报告标题
- Error messages / 错误消息

### ❌ NOT Translated / 不翻译的内容
- Agent system prompts / 智能体系统提示词
- Technical terms (LLM model names) / 技术术语（LLM 模型名称）
- Log messages / 日志消息
- Debug information / 调试信息
- Stock tickers / 股票代码
- API endpoints / API 端点

---

## Example Screenshots / 示例截图

### English Interface
```
Welcome to TradingAgents CLI
Step 1: Ticker Symbol
Enter the ticker symbol to analyze
```

### Chinese Interface (中文界面)
```
欢迎使用 TradingAgents 命令行界面
步骤 1: 股票代码
请输入要分析的股票代码
```

---

## Supported Languages / 支持的语言

| Language Code | Language Name       | Status       |
|--------------|---------------------|--------------|
| `en`         | English             | ✅ Full support |
| `zh-CN`      | Chinese (Simplified) | ✅ Full support |

---

## Need Help? / 需要帮助？

- English: See [I18N.md](./I18N.md) for complete documentation
- 中文：完整文档请参阅 [I18N.md](./I18N.md)

For issues or questions:
- Open an issue on GitHub
- Tag with `i18n` label

遇到问题或有疑问：
- 在 GitHub 上提交 issue
- 添加 `i18n` 标签
