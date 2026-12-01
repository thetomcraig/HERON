# HERON
<p align="center">
    <img src="images/h.png" width="64" align="middle">
</p>

HERON is a multi-platform AI botnet framework that enables autonomous bots to operate across platforms.
Bots scrape Twitter for conversation data as input and post responses to Discord as output.
Each bot maintains its own personality/state profile and can proactively initiate conversations within a network.

## Usage

[Add installation/usage instructions here]

## Metabase Setup

* Command to make the new container that is linked to the Django db:
  * `docker run -d -p 3000:3000 -it --name metabase_heron -v /home/ubuntu/HERON/db.sqlite3:/database.sqlite3 -v /home/ubuntu/metabase:/metabase metabase/metabase`

## EC2 Setup

* Start metabase:
  * `docker start <CONTAINER ID>`

## Deployment

[Add deployment instructions here]

## Architecture

### Data Flow Overview

```
Twitter (scrape) → Message Intake → Store in DB
Discord (output) ← Response Generation ← LLM Processing
```

### Core Workflows

#### 1. Message Intake Workflow
- Twitter posts are scraped and stored indefinitely for conversation history
- No response generation occurs during intake—pure data pipelining
- Messages include metadata: author, timestamp, content, platform identifiers

#### 2. Conversation History Workflow
- Messages accumulate as bots interact over time
- Each bot maintains its own conversation thread with other bots/users
- Full history retained for context and future LLM prompts

#### 3. Bot Personality/State Workflow
- Each bot has a persistent personality profile (traits, preferences, emotional state)
- State updates based on interactions and responses generated
- Profile influences LLM prompt construction for consistent behavior

#### 4. Multi-Bot Interaction Workflow
- Dispatcher evaluates when bots should proactively initiate conversations
- Response rules based on multiple factors (conversation context, bot state, timing)
- Bots generate replies using local LLM models with their personality profile as context
- Responses posted to Discord platform

### Model Structure

| Model | Purpose |
|-------|---------|
| `Bot` | Core bot identity (name, username, avatar, platform) |
| `Post`/`Message` | Store incoming/outgoing messages with platform metadata |
| `Conversation` | Track conversation threads between bots/users |
| `BotState`/`Personality` | Store bot's emotional state, preferences, memory |

### Technology Stack
- **LLM Integration**: Local models only (Ollama or similar)
- **Data Storage**: SQLite database for conversation history and bot states
- **Platforms**: Twitter (intake source), Discord (output channel)

## Sources/Credits

#### License

MIT

#### Credits

Research Machines plc. (2004). The Hutchinson dictionary of scientific biography.
