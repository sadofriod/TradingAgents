# Language Support Section for README

Add this section after "Installation and CLI":

---

## 🌍 Language Support

TradingAgents CLI now supports multiple languages! The user interface can be displayed in your preferred language while keeping agent prompts and technical terms in English for optimal LLM performance.

### Supported Languages

- 🇺🇸 **English** (en) - Default
- 🇨🇳 **Chinese Simplified** (zh-CN) - 中文简体

### Quick Start

**Set your language via environment variable:**
```bash
# For Chinese
export TRADINGAGENTS_LANGUAGE=zh-CN
tradingagents analyze

# For English (default)
export TRADINGAGENTS_LANGUAGE=en
tradingagents analyze
```

**Or add to your `.env` file:**
```env
TRADINGAGENTS_LANGUAGE=zh-CN
```

### What Gets Translated

✅ User interface text and menus  
✅ Status messages and prompts  
✅ Team and agent names  
✅ Report titles and headers  
✅ Error messages  

❌ Agent system prompts (kept in English for LLM consistency)  
❌ Technical terms and API names  
❌ Log messages and debug info  

For complete documentation, see [I18N.md](./I18N.md) and [LANGUAGE_GUIDE.md](./LANGUAGE_GUIDE.md).

---

This section should be inserted in the README.md after the "Installation and CLI" heading to highlight the new internationalization feature.
