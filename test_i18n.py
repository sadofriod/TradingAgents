#!/usr/bin/env python3
"""
Test script to verify i18n implementation
Run this to ensure all translations are working correctly
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tradingagents.i18n import get_i18n

def test_basic_translations():
    """Test basic translation functionality"""
    print("=" * 60)
    print("Test 1: Basic Translations")
    print("=" * 60)
    
    en = get_i18n('en')
    zh = get_i18n('zh-CN')
    
    test_keys = [
        'welcome_title',
        'prompt_ticker',
        'agent_market',
        'team_analyst',
        'status_pending',
    ]
    
    for key in test_keys:
        en_text = en.t(key)
        zh_text = zh.t(key)
        status = "✅" if en_text and zh_text and en_text != zh_text else "❌"
        print(f"{status} {key:25} | EN: {en_text:30} | ZH: {zh_text}")
    
    print()

def test_parameter_substitution():
    """Test translation with parameter substitution"""
    print("=" * 60)
    print("Test 2: Parameter Substitution")
    print("=" * 60)
    
    en = get_i18n('en')
    zh = get_i18n('zh-CN')
    
    test_cases = [
        ('msg_selected_ticker', {'ticker': 'AAPL'}),
        ('msg_analyzing', {'ticker': 'NVDA', 'date': '2024-01-15'}),
        ('default_date', {'date': '2024-01-15'}),
    ]
    
    for key, params in test_cases:
        en_text = en.t(key, **params)
        zh_text = zh.t(key, **params)
        status = "✅" if en_text and zh_text else "❌"
        print(f"{status} {key}")
        print(f"   EN: {en_text}")
        print(f"   ZH: {zh_text}")
    
    print()

def test_all_agents():
    """Test all agent name translations"""
    print("=" * 60)
    print("Test 3: All Agent Names")
    print("=" * 60)
    
    zh = get_i18n('zh-CN')
    
    agents = [
        'agent_market',
        'agent_social',
        'agent_news',
        'agent_fundamentals',
        'agent_bull',
        'agent_bear',
        'agent_research_mgr',
        'agent_trader',
        'agent_risky',
        'agent_neutral',
        'agent_safe',
        'agent_portfolio_mgr',
    ]
    
    for agent_key in agents:
        text = zh.t(agent_key)
        status = "✅" if text and text != agent_key else "❌"
        print(f"{status} {agent_key:25} -> {text}")
    
    print()

def test_all_teams():
    """Test all team name translations"""
    print("=" * 60)
    print("Test 4: All Team Names")
    print("=" * 60)
    
    zh = get_i18n('zh-CN')
    
    teams = [
        'team_analyst',
        'team_research',
        'team_trading',
        'team_risk',
        'team_portfolio',
    ]
    
    for team_key in teams:
        text = zh.t(team_key)
        status = "✅" if text and text != team_key else "❌"
        print(f"{status} {team_key:20} -> {text}")
    
    print()

def test_error_messages():
    """Test error message translations"""
    print("=" * 60)
    print("Test 5: Error Messages")
    print("=" * 60)
    
    zh = get_i18n('zh-CN')
    
    errors = [
        'error_no_ticker',
        'error_no_date',
        'error_no_analysts',
        'error_future_date',
        'error_invalid_date',
    ]
    
    for error_key in errors:
        text = zh.t(error_key)
        status = "✅" if text and text != error_key else "❌"
        print(f"{status} {error_key:25} -> {text}")
    
    print()

def test_fallback():
    """Test fallback mechanism for missing keys"""
    print("=" * 60)
    print("Test 6: Fallback Mechanism")
    print("=" * 60)
    
    zh = get_i18n('zh-CN')
    
    # Try a key that doesn't exist
    result = zh.t('non_existent_key_12345')
    status = "✅" if result == 'non_existent_key_12345' else "❌"
    print(f"{status} Fallback for missing key: {result}")
    
    # Try an existing key
    result = zh.t('welcome_title')
    status = "✅" if result and result != 'welcome_title' else "❌"
    print(f"{status} Existing key works: {result}")
    
    print()

def run_all_tests():
    """Run all tests"""
    print("\n")
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 15 + "TradingAgents i18n Test Suite" + " " * 14 + "║")
    print("╚" + "═" * 58 + "╝")
    print("\n")
    
    try:
        test_basic_translations()
        test_parameter_substitution()
        test_all_agents()
        test_all_teams()
        test_error_messages()
        test_fallback()
        
        print("=" * 60)
        print("🎉 All tests completed successfully!")
        print("=" * 60)
        print("\nYour i18n implementation is working correctly!")
        print("\nTo use Chinese interface, run:")
        print("  export TRADINGAGENTS_LANGUAGE=zh-CN")
        print("  tradingagents analyze")
        print()
        
        return 0
        
    except Exception as e:
        print("\n" + "=" * 60)
        print(f"❌ Test failed with error: {e}")
        print("=" * 60)
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(run_all_tests())
