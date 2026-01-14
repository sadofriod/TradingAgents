"""Internationalization support for TradingAgents."""

import os
from typing import Dict, Optional

class I18n:
    """Simple internationalization class for TradingAgents."""
    
    def __init__(self, language: str = "en"):
        """Initialize i18n with specified language.
        
        Args:
            language: Language code (en, zh-CN, etc.)
        """
        self.language = language
        self._translations: Dict[str, Dict[str, str]] = {}
        self._load_translations()
    
    def _load_translations(self):
        """Load translations for the current language."""
        from tradingagents.i18n import translations
        
        # Load English (default)
        self._translations["en"] = translations.EN_TRANSLATIONS
        
        # Load Chinese if requested
        if self.language.startswith("zh"):
            self._translations["zh-CN"] = translations.ZH_CN_TRANSLATIONS
    
    def t(self, key: str, **kwargs) -> str:
        """Translate a key with optional formatting parameters.
        
        Args:
            key: Translation key
            **kwargs: Format parameters
            
        Returns:
            Translated string
        """
        # Try to get translation for current language
        translations = self._translations.get(self.language, {})
        text = translations.get(key)
        
        # Fallback to English if not found
        if text is None:
            text = self._translations.get("en", {}).get(key, key)
        
        # Apply formatting if kwargs provided
        if kwargs:
            try:
                text = text.format(**kwargs)
            except (KeyError, ValueError):
                pass
        
        return text
    
    def set_language(self, language: str):
        """Change the current language.
        
        Args:
            language: New language code
        """
        self.language = language
        self._load_translations()


# Global i18n instance
_i18n_instance: Optional[I18n] = None


def get_i18n(language: Optional[str] = None) -> I18n:
    """Get or create the global i18n instance.
    
    Args:
        language: Optional language code. If None, uses env var or default.
        
    Returns:
        I18n instance
    """
    global _i18n_instance
    
    if _i18n_instance is None:
        # Get language from parameter, env var, or default to English
        lang = language or os.getenv("TRADINGAGENTS_LANGUAGE", "en")
        _i18n_instance = I18n(lang)
    elif language is not None and language != _i18n_instance.language:
        _i18n_instance.set_language(language)
    
    return _i18n_instance


def t(key: str, **kwargs) -> str:
    """Shorthand for get_i18n().t()
    
    Args:
        key: Translation key
        **kwargs: Format parameters
        
    Returns:
        Translated string
    """
    return get_i18n().t(key, **kwargs)
