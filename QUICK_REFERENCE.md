# Quick Reference: TradingAgents i18n

## 🚀 Quick Start

### Switch to Chinese
```bash
export TRADINGAGENTS_LANGUAGE=zh-CN
tradingagents analyze
```

### Switch to English
```bash
export TRADINGAGENTS_LANGUAGE=en
tradingagents analyze
```

## 📝 For Developers

### Import and Use
```python
from tradingagents.i18n import t

# Simple translation
message = t("welcome_title")

# With parameters
message = t("msg_analyzing", ticker="AAPL", date="2024-01-15")
```

### Add New Translation
```python
# In tradingagents/i18n/translations.py

EN_TRANSLATIONS = {
    # ... existing keys
    "new_key": "English text",
}

ZH_CN_TRANSLATIONS = {
    # ... existing keys
    "new_key": "中文文本",
}
```

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `I18N.md` | Complete i18n documentation |
| `LANGUAGE_GUIDE.md` | User quick start (bilingual) |
| `IMPLEMENTATION_SUMMARY.md` | Technical implementation |
| `COMPLETION_REPORT.md` | Full implementation report |
| `test_i18n.py` | Automated test suite |

## ✅ What's Translated

- UI text and menus
- Status messages
- Team names
- Agent names
- Report titles
- Error messages

## ❌ What's NOT Translated

- Agent prompts
- Technical terms
- Log messages
- Debug info
- API names

## 🧪 Testing

```bash
# Run test suite
python3 test_i18n.py

# Quick manual test
python3 -c "from tradingagents.i18n import get_i18n; print(get_i18n('zh-CN').t('welcome_title'))"
```

## 🌍 Supported Languages

- `en` - English (default)
- `zh-CN` - Chinese Simplified

## 🔗 Key Files

- Core: `tradingagents/i18n/__init__.py`
- Translations: `tradingagents/i18n/translations.py`
- CLI: `cli/main.py`, `cli/utils.py`
- Config: `.env.example`

## 💡 Tips

1. Set language in `.env` for persistence
2. Agent prompts stay in English for LLM consistency
3. Missing translations fallback to English
4. No performance impact
5. Fully backward compatible

---

**Need help?** See `I18N.md` for full documentation.
