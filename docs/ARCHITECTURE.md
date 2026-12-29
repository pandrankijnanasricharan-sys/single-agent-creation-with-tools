# Architecture Notes

## Design decisions

1. **One agent, multiple tools:** `agent.py` creates one Agno `Agent`. The functions in `tools/` are capabilities, not separate agents.
2. **Two persistence concerns:** Agno session history and user-created notes have separate SQLite files.
3. **Safe calculator:** The calculator uses `ast.parse` and a strict allowlist of operators; it never calls `eval`.
4. **Small custom functions:** Each tool has type hints and a docstring so Agno can expose a useful tool schema to the model.
5. **Testable core:** Calculator, date/time and notes functions can be tested without calling Gemini.

## Tool flow

```mermaid
sequenceDiagram
    participant User
    participant Agent as Agno Agent
    participant Model as Gemini
    participant Tool as Selected Tool
    participant DB as SQLite

    User->>Agent: Natural-language request
    Agent->>Model: Request + tool descriptions
    Model-->>Agent: Tool selection and arguments
    Agent->>Tool: Execute selected function
    Tool->>DB: Read/write (notes tools only)
    DB-->>Tool: Result
    Tool-->>Agent: Tool result
    Agent->>Model: Result + conversation context
    Model-->>Agent: Final response
    Agent-->>User: Natural-language answer
```

## Storage

- `data/agent_sessions.db`: Agno sessions and run history.
- `data/notes.db`: `notes` table managed by `tools/notes.py`.

Both files are generated at runtime and excluded from version control.
