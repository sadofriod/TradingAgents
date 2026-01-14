"""
JSON事件输出模块 - 用于Web界面集成

This module provides JSON event output functionality for the TradingAgents CLI,
enabling real-time event streaming to the web interface via stdout.
"""

import json
import sys
from datetime import datetime
from typing import Dict, Any, Optional


class JSONEventEmitter:
    """JSON事件发射器，用于向stdout输出JSON格式的事件"""
    
    def __init__(self, enabled: bool = False):
        """
        初始化JSON事件发射器
        
        Args:
            enabled: 是否启用JSON输出模式
        """
        self.enabled = enabled
    
    def emit(self, event_type: str, data: Dict[str, Any], agent: Optional[str] = None) -> None:
        """
        发射一个JSON事件到stdout
        
        Args:
            event_type: 事件类型 (progress, log, status, complete, error)
            data: 事件数据
            agent: 智能体名称（可选）
        """
        if not self.enabled:
            return
        
        event = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            "data": data
        }
        
        if agent:
            event["agent"] = agent
        
        # 输出JSON事件到stdout
        try:
            print(json.dumps(event, ensure_ascii=False), flush=True)
        except Exception as e:
            # 如果JSON序列化失败，输出错误事件
            error_event = {
                "timestamp": datetime.now().isoformat(),
                "type": "error",
                "data": {
                    "message": f"JSON serialization error: {str(e)}"
                }
            }
            print(json.dumps(error_event), flush=True)
    
    def emit_progress(self, message: str, agent: Optional[str] = None) -> None:
        """发射进度事件"""
        self.emit("progress", {"message": message}, agent)
    
    def emit_status(self, agent: str, status: str) -> None:
        """
        发射状态更新事件
        
        Args:
            agent: 智能体名称
            status: 状态 (pending, in_progress, completed, error)
        """
        self.emit("status", {"agent": agent, "status": status})
    
    def emit_log(self, log_type: str, message: str, agent: Optional[str] = None) -> None:
        """
        发射日志事件
        
        Args:
            log_type: 日志类型 (System, Reasoning, Tool Call, etc.)
            message: 日志消息
            agent: 智能体名称（可选）
        """
        self.emit("log", {"type": log_type, "message": message}, agent)
    
    def emit_tool_call(self, tool_name: str, args: Dict[str, Any], agent: Optional[str] = None) -> None:
        """发射工具调用事件"""
        self.emit("tool_call", {"tool": tool_name, "args": args}, agent)
    
    def emit_report(self, section: str, content: str) -> None:
        """发射报告章节事件"""
        self.emit("report", {"section": section, "content": content})
    
    def emit_complete(self, result: Any) -> None:
        """发射完成事件"""
        self.emit("complete", {"result": str(result)})
    
    def emit_error(self, error: str, agent: Optional[str] = None) -> None:
        """发射错误事件"""
        self.emit("error", {"message": error}, agent)
    
    def emit_init(self, ticker: str, date: str, config: Dict[str, Any]) -> None:
        """发射初始化事件"""
        self.emit("init", {
            "ticker": ticker,
            "date": date,
            "config": {
                "analysts": config.get("analysts", []),
                "research_depth": config.get("max_debate_rounds", 1),
                "llm_provider": config.get("llm_provider", "openai")
            }
        })


# 全局实例
_json_emitter: Optional[JSONEventEmitter] = None


def get_json_emitter() -> JSONEventEmitter:
    """获取全局JSON事件发射器实例"""
    global _json_emitter
    if _json_emitter is None:
        _json_emitter = JSONEventEmitter(enabled=False)
    return _json_emitter


def init_json_emitter(enabled: bool = False) -> JSONEventEmitter:
    """
    初始化全局JSON事件发射器
    
    Args:
        enabled: 是否启用JSON输出模式
        
    Returns:
        JSONEventEmitter实例
    """
    global _json_emitter
    _json_emitter = JSONEventEmitter(enabled=enabled)
    return _json_emitter
