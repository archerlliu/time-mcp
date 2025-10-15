#!/usr/bin/env python3
"""
快速测试MCP服务器功能
"""
import asyncio
import json
from datetime import datetime
from beijing_time_mcp.server import BeijingTimeServer


async def test_server():
    """测试MCP服务器功能"""
    print("🧪 测试北京时间MCP服务器...")
    
    # 创建服务器实例
    server = BeijingTimeServer()
    
    # 测试获取北京时间
    print("\n⏰ 测试获取北京时间:")
    result = await server._get_beijing_time({})
    print("默认格式:")
    print(result.content[0].text)
    
    # 测试中文格式
    print("\n🈳 测试中文格式:")
    result = await server._get_beijing_time({"format": "%Y年%m月%d日 %H时%M分%S秒"})
    print(result.content[0].text)
    
    # 测试只有日期
    print("\n📅 测试只有日期:")
    result = await server._get_beijing_time({"format": "%Y-%m-%d"})
    print(result.content[0].text)
    
    # 测试只有时间
    print("\n🕐 测试只有时间:")
    result = await server._get_beijing_time({"format": "%H:%M:%S"})
    print(result.content[0].text)
    
    print("\n✅ 所有测试完成!")


if __name__ == "__main__":
    asyncio.run(test_server())