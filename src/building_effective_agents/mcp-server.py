from mcp.server import  MCPServer

mcp = MCPServer('hello')

@mcp.tool()
def add(a: float, b: float) -> float:
    """将 a 和 b 做加法, 即 (a + b)"""
    return a + b

@mcp.tool()
def subtract(a: float, b: float) -> float:
    """将 a 和 b 做减法, 即 (a - b)"""
    return a - b

@mcp.resource("greeting://{name}")
def greet(name: str) -> str:
    """向 name 打招呼"""
    return f"Hello, {name}!"

@mcp.prompt()
def summarize(text: str) -> str:
    """总结原始消息 text"""
    return f"总结下列消息, 要求精简却又不丢失信息:\n\n{text}"

if __name__ == '__main__':
    mcp.run()
