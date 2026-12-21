# ReaperAgents

An approach to develope MCP-enabled LLMs and agents for controlling the Reaper DAW.
- Currently the focus is to provide agents visibility and control of **MIDI notes and tracks**. Audio will be added in the future. 
- For this to work, you have to have **a project open in Reaper DAW**, which the LLM/agent will see and interact with.
- Since this project is in an experimental state, please **do not run it on a project you care about**, because model system can be unpredictable!

To run, the setup includes an LLM (Ollama for local), an MCP (fork of `reaper-daemon`) and a framework for running the model using an MCP (e.g., Ollmcp) or agents (e.g., Deep Agents).

This repo includes a quick tutorial with a simple Match MCP for getting one's feet wet with basic concepts on MCP and LLM tool calling.

# Examples

For example, the system is able to carry out effectively (using Qwen3:8b, and most of them using Qwen3:4b), the following tasks:

- `Can you please show me the notes of the first item of the first midi track?`

- `Can you please change the pitch of the second note in the second midi track to three semitones higher?`

It can also carry out more elaborate combinations of tasks, e.g.:

- **User**: `Can you please add a new midi track and generate eight notes with random pitches between 60 and 72 at the first eight beats, with 1 beat duration and random velocities between 80 and 120?`

- **System**: `[Creates notes]`

- **User**: `Can you please change the notes that don't belong to the C major scale, with their closest ones that belong to C major? Avoid repetitions.`.

- **System**: `[If it is impossible to avoid repetitions and move out-of-C major notes to C major ones, it reports it. Else performs the task.]`

- **User**: `If it is impossible to move to closest notes and avoid repetitions, please let go of the constraint to move to the closes note, but keep the constraint to avoid repetitions.`

- **System**: `[Moves notes correctly]`

- **User**: `Can you please add a new track and harmonize this melody with four equally-distant Western-style three-voice chords?`

- **System**: `[Performs task]`

# How to setup

The setup that is described in this repository includes local LLMs using Ollama (LLM from other providers are also compatible), a modified MCP of `reaper-daemon` and Ollmcp and Deep Agents for running the LLM with the MCP.

## LLMs

The system has been tested with Ollama models; especially effective in the below-8b category was Qwen3:8b. Please see instructions on how to setup Ollama online.

## MCP

The project uses `reaper-daemon` MCP and especially the `reaper_midi_mcp.py` currently available in this [fork](https://github.com/maximoskp/reaper-daemon) of the [original](https://github.com/wretcher207/reaper-daemon) repository.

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

Please see instructinos online on how to setup Ollmcp. The system has been tested when loaded with the Ollama model of choice and the MCP configuration JSON as follows:

`ollmcp --model qwen3:8b --servers-json /Path/To/reaper_midi_config.json`

Cataloguing some models and their effectiveness:

- Working:

`ollmcp --model qwen3:8b --servers-json ./reaper_midi_config.json`
`ollmcp --model qwen3:4b --servers-json ./reaper_midi_config.json`

- Not working

`ollmcp --model phi4-mini:latest --servers-json ./reaper_midi_config.json`
`ollmcp --model ilsp/llama-krikri-8b-instruct:latest --servers-json ./reaper_midi_config.json`
`ollmcp --model llama3.2:3b --servers-json ./reaper_midi_config.json`

## Useful Ollmpc commands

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
