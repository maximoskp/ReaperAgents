# ReaperController
Developing agents that read and control the Reaper DAW.

For running Ollama with the MCP of reaper-daemon:

Install:

`pip install mcp-client-for-ollama`

Then make a config file like so:

`reaper_client.py` with content:

```

{
  "mcpServers": {
    "reaper-daemon": {
      "command": "python",
      "args": ["/Users/max/repos/reaper-daemon/reaper_mcp.py"]
    }
  }
}

```

Then run:

`ollmcp --model qwen2.5-coder:7b --servers-json ./reaper_config.json`

Navigate the menus there to see which tools are offered.