"""Translation strings for TradingAgents CLI and UI."""

# English translations (base language)
EN_TRANSLATIONS = {
    # Welcome and branding
    "welcome_title": "Welcome to TradingAgents",
    "welcome_subtitle": "Multi-Agents LLM Financial Trading Framework",
    "welcome_description": "TradingAgents: Multi-Agents LLM Financial Trading Framework - CLI",
    "welcome_workflow": "Workflow Steps:",
    "welcome_workflow_steps": "I. Analyst Team → II. Research Team → III. Trader → IV. Risk Management → V. Portfolio Management",
    "welcome_built_by": "Built by [Tauric Research](https://github.com/TauricResearch)",
    
    # Step prompts
    "step_ticker_title": "Step 1: Ticker Symbol",
    "step_ticker_prompt": "Enter the ticker symbol to analyze",
    "step_date_title": "Step 2: Analysis Date",
    "step_date_prompt": "Enter the analysis date (YYYY-MM-DD)",
    "step_analysts_title": "Step 3: Analysts Team",
    "step_analysts_prompt": "Select your LLM analyst agents for the analysis",
    "step_depth_title": "Step 4: Research Depth",
    "step_depth_prompt": "Select your research depth level",
    "step_provider_title": "Step 5: OpenAI backend",
    "step_provider_prompt": "Select which service to talk to",
    "step_thinking_title": "Step 6: Thinking Agents",
    "step_thinking_prompt": "Select your thinking agents for analysis",
    
    # Input prompts
    "prompt_ticker": "Enter the ticker symbol to analyze:",
    "prompt_date": "Enter the analysis date (YYYY-MM-DD):",
    "prompt_analysts": "Select Your [Analysts Team]:",
    "prompt_depth": "Select Your [Research Depth]:",
    "prompt_provider": "Select your LLM Provider:",
    "prompt_shallow_thinker": "Select Your [Quick-Thinking LLM Engine]:",
    "prompt_deep_thinker": "Select Your [Deep-Thinking LLM Engine]:",
    
    # Instructions
    "instruction_checkbox": "\n- Press Space to select/unselect analysts\n- Press 'a' to select/unselect all\n- Press Enter when done",
    "instruction_select": "\n- Use arrow keys to navigate\n- Press Enter to select",
    
    # Validation messages
    "validate_ticker": "Please enter a valid ticker symbol.",
    "validate_date": "Please enter a valid date in YYYY-MM-DD format.",
    "validate_analysts": "You must select at least one analyst.",
    
    # Error messages
    "error_no_ticker": "No ticker symbol provided. Exiting...",
    "error_no_date": "No date provided. Exiting...",
    "error_no_analysts": "No analysts selected. Exiting...",
    "error_no_depth": "No research depth selected. Exiting...",
    "error_no_provider": "no OpenAI backend selected. Exiting...",
    "error_no_shallow": "No shallow thinking llm engine selected. Exiting...",
    "error_no_deep": "No deep thinking llm engine selected. Exiting...",
    "error_future_date": "Error: Analysis date cannot be in the future",
    "error_invalid_date": "Error: Invalid date format. Please use YYYY-MM-DD",
    
    # Analyst types
    "analyst_market": "Market Analyst",
    "analyst_social": "Social Media Analyst",
    "analyst_news": "News Analyst",
    "analyst_fundamentals": "Fundamentals Analyst",
    
    # Research depth options
    "depth_shallow": "Shallow - Quick research, few debate and strategy discussion rounds",
    "depth_medium": "Medium - Middle ground, moderate debate rounds and strategy discussion",
    "depth_deep": "Deep - Comprehensive research, in depth debate and strategy discussion",
    
    # Team names
    "team_analyst": "Analyst Team",
    "team_research": "Research Team",
    "team_trading": "Trading Team",
    "team_risk": "Risk Management",
    "team_portfolio": "Portfolio Management",
    
    # Agent names
    "agent_market": "Market Analyst",
    "agent_social": "Social Analyst",
    "agent_news": "News Analyst",
    "agent_fundamentals": "Fundamentals Analyst",
    "agent_bull": "Bull Researcher",
    "agent_bear": "Bear Researcher",
    "agent_research_mgr": "Research Manager",
    "agent_trader": "Trader",
    "agent_risky": "Risky Analyst",
    "agent_neutral": "Neutral Analyst",
    "agent_safe": "Safe Analyst",
    "agent_portfolio_mgr": "Portfolio Manager",
    
    # Status
    "status_pending": "pending",
    "status_in_progress": "in_progress",
    "status_completed": "completed",
    "status_error": "error",
    
    # Panel titles
    "panel_progress": "Progress",
    "panel_messages": "Messages & Tools",
    "panel_current_report": "Current Report",
    "panel_complete_report": "Complete Analysis Report",
    
    # Report sections
    "report_market": "Market Analysis",
    "report_sentiment": "Social Sentiment",
    "report_news": "News Analysis",
    "report_fundamentals": "Fundamentals Analysis",
    "report_research_decision": "Research Team Decision",
    "report_trading_plan": "Trading Team Plan",
    "report_portfolio_decision": "Portfolio Management Decision",
    
    # Report titles
    "report_title_analyst": "I. Analyst Team Reports",
    "report_title_research": "II. Research Team Decision",
    "report_title_trading": "III. Trading Team Plan",
    "report_title_risk": "IV. Risk Management Team Decision",
    "report_title_portfolio": "V. Portfolio Manager Decision",
    
    # Messages
    "msg_selected_ticker": "Selected ticker: {ticker}",
    "msg_analysis_date": "Analysis date: {date}",
    "msg_selected_analysts": "Selected analysts: {analysts}",
    "msg_analyzing": "Analyzing {ticker} on {date}...",
    "msg_analysis_complete": "Completed analysis for {date}",
    "msg_waiting_report": "Waiting for analysis report...",
    "msg_selected": "Selected analysts:",
    "msg_you_selected": "You selected: {name}\tURL: {url}",
    "msg_showing_messages": "Showing last {shown} of {total} messages",
    
    # Statistics footer
    "stats_footer": "Tool Calls: {tool_calls} | LLM Calls: {llm_calls} | Generated Reports: {reports}",
    
    # Table headers
    "table_time": "Time",
    "table_type": "Type",
    "table_content": "Content",
    "table_team": "Team",
    "table_agent": "Agent",
    "table_status": "Status",
    
    # Default values
    "default_ticker": "SPY",
    "default_date": "Default: {date}",
}

# Chinese translations
ZH_CN_TRANSLATIONS = {
    # Welcome and branding (keep brand name in English)
    "welcome_title": "欢迎使用 TradingAgents",
    "welcome_subtitle": "多智能体 LLM 金融交易框架",
    "welcome_description": "TradingAgents: 多智能体 LLM 金融交易框架 - 命令行界面",
    "welcome_workflow": "工作流程步骤：",
    "welcome_workflow_steps": "I. 分析师团队 → II. 研究团队 → III. 交易员 → IV. 风险管理 → V. 投资组合管理",
    "welcome_built_by": "由 [Tauric Research](https://github.com/TauricResearch) 构建",
    
    # Step prompts
    "step_ticker_title": "步骤 1: 股票代码",
    "step_ticker_prompt": "请输入要分析的股票代码",
    "step_date_title": "步骤 2: 分析日期",
    "step_date_prompt": "请输入分析日期（格式：YYYY-MM-DD）",
    "step_analysts_title": "步骤 3: 分析师团队",
    "step_analysts_prompt": "请选择用于分析的 LLM 分析师智能体",
    "step_depth_title": "步骤 4: 研究深度",
    "step_depth_prompt": "请选择研究深度级别",
    "step_provider_title": "步骤 5: OpenAI 后端",
    "step_provider_prompt": "请选择要使用的服务",
    "step_thinking_title": "步骤 6: 思考智能体",
    "step_thinking_prompt": "请选择用于分析的思考智能体",
    
    # Input prompts
    "prompt_ticker": "请输入要分析的股票代码：",
    "prompt_date": "请输入分析日期（格式：YYYY-MM-DD）：",
    "prompt_analysts": "请选择【分析师团队】：",
    "prompt_depth": "请选择【研究深度】：",
    "prompt_provider": "请选择 LLM 服务提供商：",
    "prompt_shallow_thinker": "请选择【快速思考 LLM 引擎】：",
    "prompt_deep_thinker": "请选择【深度思考 LLM 引擎】：",
    
    # Instructions
    "instruction_checkbox": "\n- 按空格键选择/取消选择分析师\n- 按 'a' 键全选/取消全选\n- 按回车键完成选择",
    "instruction_select": "\n- 使用方向键导航\n- 按回车键选择",
    
    # Validation messages
    "validate_ticker": "请输入有效的股票代码。",
    "validate_date": "请输入有效的日期格式（YYYY-MM-DD）。",
    "validate_analysts": "至少选择一个分析师。",
    
    # Error messages
    "error_no_ticker": "未提供股票代码。正在退出...",
    "error_no_date": "未提供日期。正在退出...",
    "error_no_analysts": "未选择分析师。正在退出...",
    "error_no_depth": "未选择研究深度。正在退出...",
    "error_no_provider": "未选择 OpenAI 后端。正在退出...",
    "error_no_shallow": "未选择快速思考 LLM 引擎。正在退出...",
    "error_no_deep": "未选择深度思考 LLM 引擎。正在退出...",
    "error_future_date": "错误：分析日期不能是未来日期",
    "error_invalid_date": "错误：无效的日期格式。请使用 YYYY-MM-DD 格式",
    
    # Analyst types
    "analyst_market": "市场分析师",
    "analyst_social": "社交媒体分析师",
    "analyst_news": "新闻分析师",
    "analyst_fundamentals": "基本面分析师",
    
    # Research depth options
    "depth_shallow": "浅层 - 快速研究，少量辩论和策略讨论轮次",
    "depth_medium": "中等 - 中等程度，适度的辩论轮次和策略讨论",
    "depth_deep": "深层 - 全面研究，深入辩论和策略讨论",
    
    # Team names
    "team_analyst": "分析师团队",
    "team_research": "研究团队",
    "team_trading": "交易团队",
    "team_risk": "风险管理",
    "team_portfolio": "投资组合管理",
    
    # Agent names
    "agent_market": "市场分析师",
    "agent_social": "社交分析师",
    "agent_news": "新闻分析师",
    "agent_fundamentals": "基本面分析师",
    "agent_bull": "看涨研究员",
    "agent_bear": "看跌研究员",
    "agent_research_mgr": "研究经理",
    "agent_trader": "交易员",
    "agent_risky": "激进分析师",
    "agent_neutral": "中性分析师",
    "agent_safe": "保守分析师",
    "agent_portfolio_mgr": "投资组合经理",
    
    # Status
    "status_pending": "等待中",
    "status_in_progress": "进行中",
    "status_completed": "已完成",
    "status_error": "错误",
    
    # Panel titles
    "panel_progress": "进度",
    "panel_messages": "消息与工具",
    "panel_current_report": "当前报告",
    "panel_complete_report": "完整分析报告",
    
    # Report sections
    "report_market": "市场分析",
    "report_sentiment": "社交情绪",
    "report_news": "新闻分析",
    "report_fundamentals": "基本面分析",
    "report_research_decision": "研究团队决策",
    "report_trading_plan": "交易团队计划",
    "report_portfolio_decision": "投资组合管理决策",
    
    # Report titles
    "report_title_analyst": "I. 分析师团队报告",
    "report_title_research": "II. 研究团队决策",
    "report_title_trading": "III. 交易团队计划",
    "report_title_risk": "IV. 风险管理团队决策",
    "report_title_portfolio": "V. 投资组合经理决策",
    
    # Messages
    "msg_selected_ticker": "已选择股票代码：{ticker}",
    "msg_analysis_date": "分析日期：{date}",
    "msg_selected_analysts": "已选择分析师：{analysts}",
    "msg_analyzing": "正在分析 {ticker}（{date}）...",
    "msg_analysis_complete": "已完成 {date} 的分析",
    "msg_waiting_report": "等待分析报告...",
    "msg_selected": "已选择分析师：",
    "msg_you_selected": "您选择了：{name}\t地址：{url}",
    "msg_showing_messages": "显示最近 {shown} 条消息，共 {total} 条",
    
    # Statistics footer
    "stats_footer": "工具调用：{tool_calls} | LLM 调用：{llm_calls} | 生成报告：{reports}",
    
    # Table headers
    "table_time": "时间",
    "table_type": "类型",
    "table_content": "内容",
    "table_team": "团队",
    "table_agent": "智能体",
    "table_status": "状态",
    
    # Default values
    "default_ticker": "SPY",
    "default_date": "默认值：{date}",
}
