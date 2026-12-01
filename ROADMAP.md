## 学习过程

1. 构建基本的 [mcp-server](src\building_effective_agents\mcp-server.py), 并且使用 opencode 作为宿主使用该 mcp 提供的服务

    [教程参考](https://py.sdk.modelcontextprotocol.io/zh/)
    
    ![opencode-with-mine-mcp](.assert\opencode-with-mine-mcp.png)

2. 使用 antropic 构建一个基本 [tui-chat-bot](src\building_effective_agents\chat.py) 

    [教程参考](https://platform.claude.com/docs/zh-CN/cli-sdks-libraries/sdks/python)

    ![chatbot](.assert\chatbot.png)

## 下一步

使用 anthropic-sdk 构建一个最基本的 loop, 工具使用该 mcp 提供.
