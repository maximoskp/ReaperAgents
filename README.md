# ReaperController

Local-first approach for developing an MCP and agents for controlling MIDI notes and tracks in the Reaper DAW. The goal is to provide agents visibility and control of the content of the MIDI files in Reaper.

It includes a quick tutorial with a simple Match MCP for getting one's feet wet with basic concepts on MCP and LLM tool calling.

# How to setup

## LLMs

The system has been tested with Ollama models; especially effective in the below-8b category was Qwen3:8b.

## MCP

The project uses `reaper-daemon` MCP and especially the `reaper_midi_mcp.py` currently available in this (fork)[https://github.com/maximoskp/reaper-daemon] of the (original)[https://github.com/wretcher207/reaper-daemon] repository.

To include this server, a configuration JSON is necessary, as follows:

```

{
  "mcpServers": {
    "midi": {
      "command": "/Path/To/Python/python",
      "args": [
        "/Path/To/Repo/reaper-daemon/reaper_midi_mcp.py"
      ]
    }
  }
}

```

See `reaper-midi-mcp/reaper_midi_config.json`.

# Ollmcp

The system has been tested when loaded with the Ollama model of choice and the MCP configuration JSON as follows:

`ollmcp --model qwen3:8b --servers-json /Path/To/reaper_config.json`

Cataloguing some models and their effectiveness:

- Working:

`ollmcp --model qwen3:8b --servers-json ./reaper_midi_config.json`
`ollmcp --model qwen3:4b --servers-json ./reaper_midi_config.json`

- Not working

`ollmcp --model phi4-mini:latest --servers-json ./reaper_midi_config.json`
`ollmcp --model ilsp/llama-krikri-8b-instruct:latest --servers-json ./reaper_midi_config.json`
`ollmcp --model llama3.2:3b --servers-json ./reaper_midi_config.json`

### Ollmpc commands

- `/t`: Toggle available tools.
- `/ste`: Show tool execution.
- `/hil`: Human in the loop.
- `/re`: Reasoning effort.
- `/mc`: Model configuration - for setting context etc.
- `/ci`: Context informatoin.
- `/clear`: Restart conversation.

## Dcode

A few test were conducted with Deep Agents, but initial results with such small models are discouraging.

`dcode --model ollama:qwen3:8b --mcp-config reaper_midi_config.json --model-params '{"reasoning": true}'`

### Example questions

Can you please show me the notes of the first item of the first midi track?

Can you please change the pitch of the second note in the second midi track to three semitones higher?

Can you please add a new midi track and generate eight notes with random pitches between 60 and 72 at the first eight beats, with 1 beat duration and random velocities between 80 and 120?
