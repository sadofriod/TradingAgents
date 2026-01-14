#!/usr/bin/env python3
"""
测试JSON输出功能

Usage:
    python test_json_output.py
"""

import subprocess
import json
import sys
from datetime import datetime

def test_json_output():
    """测试Python CLI的JSON输出模式"""
    print("🧪 Testing TradingAgents JSON Output Mode")
    print("=" * 60)
    
    # 运行CLI with JSON mode
    cmd = [
        "python", "-m", "cli.main", "analyze",
        "--json",
        "--ticker", "SPY",
        "--date", "2024-05-10"
    ]
    
    print(f"Running command: {' '.join(cmd)}")
    print("-" * 60)
    
    try:
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )
        
        event_count = 0
        event_types = {}
        
        # Read JSON events from stdout
        for line in process.stdout:
            line = line.strip()
            if not line:
                continue
            
            try:
                event = json.loads(line)
                event_count += 1
                event_type = event.get('type', 'unknown')
                event_types[event_type] = event_types.get(event_type, 0) + 1
                
                # Print event summary
                timestamp = event.get('timestamp', '')
                agent = event.get('agent', '')
                data = event.get('data', {})
                
                if event_type == 'status':
                    print(f"📊 STATUS: {data.get('agent')} -> {data.get('status')}")
                elif event_type == 'progress':
                    print(f"⚙️  PROGRESS: {data.get('message', '')[:50]}...")
                elif event_type == 'log':
                    log_type = data.get('type', '')
                    msg = data.get('message', '')[:50]
                    print(f"📝 LOG [{log_type}]: {msg}...")
                elif event_type == 'tool_call':
                    tool = data.get('tool', '')
                    print(f"🔧 TOOL CALL: {tool}")
                elif event_type == 'report':
                    section = data.get('section', '')
                    print(f"📄 REPORT: {section}")
                elif event_type == 'complete':
                    print(f"✅ COMPLETE")
                elif event_type == 'error':
                    print(f"❌ ERROR: {data.get('message', '')}")
                elif event_type == 'init':
                    print(f"🚀 INIT: {data.get('ticker')} @ {data.get('date')}")
                
            except json.JSONDecodeError as e:
                print(f"⚠️  Invalid JSON: {line}")
                continue
        
        # Wait for process to complete
        process.wait()
        
        print()
        print("=" * 60)
        print(f"✅ Test completed successfully!")
        print(f"📊 Statistics:")
        print(f"   Total events: {event_count}")
        print(f"   Event types:")
        for event_type, count in sorted(event_types.items()):
            print(f"     - {event_type}: {count}")
        
        if process.returncode == 0:
            print("✅ Process exited successfully")
            return True
        else:
            print(f"❌ Process exited with code {process.returncode}")
            stderr = process.stderr.read()
            if stderr:
                print(f"STDERR: {stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_json_output()
    sys.exit(0 if success else 1)
