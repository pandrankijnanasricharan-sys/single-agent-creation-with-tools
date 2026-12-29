<div align="center">

# 🤖 Smart Productivity Assistant

### A Single AI Agent with Practical Tools, Built Using Agno + Google Gemini

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Agno](https://img.shields.io/badge/Agent%20Framework-Agno-6C5CE7)](https://www.agno.com/)
[![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4?logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Tests](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org/)

**Internship Task · Week 03 · Single Agent Creation with Tools**

</div>

---

## 📌 Project Overview

The **Smart Productivity Assistant** is a command-line AI assistant built around one Agno agent powered by Google's Gemini model. Instead of creating a separate chatbot for every capability, this project gives one agent access to a collection of tools and lets the model decide which tool is appropriate for the user's request.

The assistant can perform calculations, search the web, retrieve the current date and time, and save or retrieve personal notes using SQLite. It also stores conversation sessions so that follow-up questions can use earlier context.

This project demonstrates a central agentic-AI concept:

> An AI agent does more than generate text. It can select and call tools, observe their results, and use those results to complete a task.

## 🎯 Objectives

- Create a **single AI agent** using the Agno framework.
- Connect the agent to Google Gemini.
- Integrate custom Python functions as callable tools.
- Integrate a prebuilt web-search toolkit.
- Allow the model to select tools based on the user's natural-language request.
- Persist notes and conversation history using SQLite.
- Handle invalid inputs and tool failures gracefully.
- Test core tool logic independently of the Gemini API.

## ✨ Features

| Capability | Tool / component | What it does |
|---|---|---|
| Mathematical calculations | `calculate` | Evaluates safe arithmetic expressions without executing arbitrary Python code. |
| Web research | `DuckDuckGoTools` | Searches the web for information that may be current or changing. |
| Date and time | `get_current_datetime` | Returns the current date and time in an IANA timezone. |
| Save notes | `save_note` | Inserts a note with a title, content and category into SQLite. |
| Search notes | `search_notes` | Finds saved notes by keyword or phrase. |
| List notes | `list_notes` | Lists recent notes, optionally filtered by category. |
| Conversation continuity | Agno `SqliteDb` | Persists agent sessions and makes previous runs available as context. |

### Why is this a single-agent project?

There is only **one `Agent` instance** responsible for understanding the user's request and selecting the required tool. The calculator, date/time and note functions are tools—not separate agents.

For example:

- "What is 18% of 2,500?" → the agent can call `calculate`.
- "Search for recent developments in RAG." → the agent can call DuckDuckGo.
- "Save a note about my internship deadline." → the agent can call `save_note`.
- "What did I save about my internship?" → the agent can call `search_notes`.

A request can also require more than one tool. The agent instructions allow multiple tool calls when they are genuinely needed.

## 🧰 Technology Stack

| Technology | Role |
|---|---|
| Python 3.10+ | Main programming language |
| Agno | Agent framework and tool orchestration |
| Google Gemini | Language model and tool-selection reasoning |
| DuckDuckGo (`ddgs`) | Web search |
| SQLite | Local persistent storage |
| SQLAlchemy | Database dependency used by Agno's SQLite storage |
| python-dotenv | Environment-variable configuration |
| pytest | Automated tests |

## 🏗️ Architecture

```mermaid
flowchart TD
    U[User] --> CLI[Command-line Interface]
    CLI --> A[Single Agno Agent]
    A <--> G[Google Gemini]
    A --> T{Select Tool}
    T --> C[Calculator]
    T --> W[DuckDuckGo Web Search]
    T --> D[Date and Time]
    T --> N[Notes Manager]
    N --> DB[(Notes SQLite Database)]
    A <--> H[(Agent Session SQLite Database)]
    C --> A
    W --> A
    D --> A
    DB --> N
    A --> R[Response to User]
    R --> U
```

### Request lifecycle

1. The user enters a natural-language request.
2. The Agno agent sends the request and available tool descriptions to Gemini.
3. Gemini determines whether a tool is needed and selects the appropriate function.
4. Agno executes the selected tool and returns its result to the agent.
5. Gemini uses the tool result to prepare a natural-language response.
6. Agno stores the run in the configured SQLite session database.

The agent's conversation history and the user's notes are stored separately.

## 📁 Project Structure

```text
smart-productivity-assistant/
│
├── agent.py                 # Single Agno agent and tool registration
├── main.py                  # Interactive command-line application
├── config.py                # Environment-based configuration
│
├── tools/
│   ├── __init__.py
│   ├── calculator.py        # Safe arithmetic calculator
│   ├── datetime_tool.py    # Timezone-aware date and time
│   └── notes.py             # SQLite note operations
│
├── tests/
│   ├── test_calculator.py
│   ├── test_datetime.py
│   └── test_notes.py
│
├── data/                    # Created automatically at runtime
│   ├── agent_sessions.db
│   └── notes.db
│
├── .env.example             # Environment-variable template
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Prerequisites

Make sure the following are installed:

- Python 3.10 or newer
- pip
- Git (optional, for cloning the repository)
- A Google Gemini API key

Create a free API key through [Google AI Studio](https://aistudio.google.com/apikey). Availability, model access and usage limits depend on your Google account and current Google AI Studio policies.

### 2. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd smart-productivity-assistant
```

If you downloaded the project ZIP, extract it and open the extracted project folder in your terminal or VS Code.

### 3. Create a virtual environment

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file from the supplied template.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder:

```env
GOOGLE_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash
AGENT_DB_PATH=data/agent_sessions.db
NOTES_DB_PATH=data/notes.db
DEFAULT_TIMEZONE=Asia/Kolkata
HISTORY_RUNS=5
```

Keep your API key private. Never commit `.env` to GitHub.

> **Model note:** `GEMINI_MODEL` is configurable. If the default model is not available to your API account, change it to a Gemini model currently supported by your account.

## ▶️ Running the Assistant

### Interactive chat

```bash
python main.py
```

The assistant starts an interactive terminal session. Enter requests naturally.

### Ask a single question

```bash
python main.py --once "Calculate 15 percent of 4800"
```

### Start a fresh conversation session

```bash
python main.py --new-session
```

### Continue a named session

```bash
python main.py --session internship
```

Use the same session ID again to continue that conversation. The default session ID is `default`.

## 💬 Example Prompts

Try these prompts after starting the assistant.

### 1. Calculator

```text
Calculate (2500 * 0.18) + 2500.
```

```text
What is the monthly payment if I divide 48,000 equally over 12 months?
```

### 2. Web Search

```text
Search the web for recent developments in AI agents.
```

```text
Find information about the Agno agent framework and summarize its purpose.
```

### 3. Date and Time

```text
What is today's date and current time in India?
```

```text
What time is it in Europe/London?
```

### 4. Notes Manager

```text
Save a note titled "Week 3 Internship" with content
"Build a single AI agent with tools using Agno and Gemini"
in the category "internship".
```

```text
Search my notes for "Agno".
```

```text
Show my latest notes in the internship category.
```

### 5. Multi-step requests

```text
Calculate 18 percent GST on 2500 and save the result as a note
in the category "finance".
```

```text
Search for the latest information about RAG evaluation,
then save a short summary as a note in the category "research".
```

The model decides whether one or multiple tools are needed. Exact tool selection may vary with the wording of the request.

## 🧪 Testing

The core custom tools have automated tests. These tests do not require a Gemini API key or live web access.

Run all tests from the project root:

```bash
python -m pytest -v
```

Run an individual test module:

```bash
python -m pytest tests/test_calculator.py -v
python -m pytest tests/test_notes.py -v
python -m pytest tests/test_datetime.py -v
```

The tests cover:

- Correct arithmetic evaluation.
- Division-by-zero handling.
- Rejection of arbitrary Python expressions.
- Power-operation limits.
- Saving and searching notes.
- Filtering notes by category.
- Empty-input validation.
- Valid and invalid timezone handling.

## 💾 Data Persistence

The project uses two separate SQLite databases.

| Database | Purpose |
|---|---|
| `data/agent_sessions.db` | Stores Agno agent sessions and conversation runs. |
| `data/notes.db` | Stores notes created through the Notes Manager tools. |

Both databases are created automatically when required.

### Notes table

| Column | Description |
|---|---|
| `id` | Unique note identifier |
| `title` | Note title |
| `content` | Note body |
| `category` | Note category |
| `created_at` | Creation timestamp |

Conversation history is enabled using Agno's `add_history_to_context` option. The `HISTORY_RUNS` setting controls how many previous runs are included in the model context.

The SQLite files are local to the project. Back them up if you want to preserve your data when moving the project.

## 🔐 Safety and Error Handling

- The calculator parses arithmetic expressions with Python's AST instead of using `eval`.
- Calculator input is restricted to supported numeric operators.
- Power operations and expression size are bounded.
- Notes are inserted using parameterized SQL queries.
- Empty or excessively long note fields are rejected.
- Search results and external web content are treated as untrusted information.
- API keys are loaded from environment variables and excluded from Git.
- Tool errors are returned in a readable form rather than silently treated as successful operations.

This is an educational project, not a production-grade multi-user service. Do not store passwords, financial credentials, or sensitive personal information in notes.

## 🛠️ Configuration

| Variable | Default | Purpose |
|---|---|---|
| `GOOGLE_API_KEY` | Required | Google AI Studio API key |
| `GEMINI_MODEL` | `gemini-3.5-flash` | Gemini model identifier |
| `AGENT_DB_PATH` | `data/agent_sessions.db` | Agent history database |
| `NOTES_DB_PATH` | `data/notes.db` | Notes database |
| `DEFAULT_TIMEZONE` | `Asia/Kolkata` | Default timezone |
| `HISTORY_RUNS` | `5` | Number of previous runs included in context |

## 🧩 How to Add Another Tool

1. Create a Python function in the `tools/` directory.
2. Add type hints and a clear docstring describing its arguments.
3. Implement validation and useful error messages.
4. Import the function in `agent.py`.
5. Add the function to the agent's `tools` list.
6. Update `AGENT_INSTRUCTIONS` to explain when the agent should call it.
7. Write tests for the new function.

Agno uses tool function descriptions and schemas to make tools available to the model.

## ⚠️ Limitations

- A Gemini API key and internet connection are needed to run the AI agent.
- DuckDuckGo search can be rate-limited or temporarily unavailable.
- Search results may not always be complete or up to date; verify important information at its source.
- The assistant runs locally through a command-line interface; it does not include a hosted web application.
- Notes and session history are stored on the local machine and are not synchronized across devices.
- The agent's tool choice depends on the model and the clarity of the request.

## 🧯 Troubleshooting

| Problem | Possible solution |
|---|---|
| `GOOGLE_API_KEY is missing` | Copy `.env.example` to `.env` and add your actual API key. |
| `ModuleNotFoundError` | Activate the virtual environment and run `pip install -r requirements.txt`. |
| Model not found / unsupported model | Change `GEMINI_MODEL` to a model available to your API account. |
| `429` or quota error | Check Google AI Studio quota and retry later. |
| DuckDuckGo search fails | Check internet connectivity and update `ddgs` if needed. |
| SQLite database error | Check that the project directory is writable and the database is not locked by another process. |
| PowerShell activation blocked | Use Command Prompt activation or adjust the execution policy for the current user. |
| Invalid timezone | Use an IANA timezone such as `Asia/Kolkata` or `Europe/London`. |

## 📚 Learning Outcomes

By completing this project, the following concepts are demonstrated:

1. Creating an AI agent using the Agno framework.
2. Connecting a Google Gemini model to an agent.
3. Registering custom Python functions as tools.
4. Integrating a prebuilt tool toolkit.
5. Understanding model-driven tool selection and function calling.
6. Handling tool outputs and errors.
7. Persisting structured data using SQLite.
8. Maintaining conversation context across runs.
9. Separating configuration, agent logic, tools and tests.
10. Testing tool functions independently of the language model.

## 📸 Suggested Submission Evidence

Before submitting the project, capture screenshots showing:

1. The project structure in VS Code.
2. The assistant starting successfully in the terminal.
3. A successful calculator request.
4. A successful web-search request.
5. A date/time request.
6. Saving a note and retrieving it in a later request.
7. A follow-up question demonstrating conversation history.
8. The automated test suite passing.

Do not include your `.env` file or expose your API key in screenshots.

## 🚀 Future Improvements

Possible extensions beyond the Week 03 scope:

- Add a Streamlit or web-based chat interface.
- Add note update and deletion operations with confirmation.
- Add export of notes to Markdown or CSV.
- Add user authentication and per-user data separation.
- Add structured tool-call logging and performance metrics.
- Add more tools such as task management, reminders and file search.

## 📖 References

- [Instructor's December 2026 Internship Repository](https://github.com/list-tuple/Dec2026_Internship)
- [Agno Documentation](https://docs.agno.com/)
- [Agno Agent Documentation](https://docs.agno.com/agents)
- [Agno Toolkits](https://docs.agno.com/tools)
- [Agno SQLite Database](https://docs.agno.com/database/providers/sqlite/usage/sqlite-for-agent)
- [Google AI Studio](https://aistudio.google.com/apikey)
- [Google Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [Python Documentation](https://docs.python.org/3/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [pytest Documentation](https://docs.pytest.org/)

---

<div align="center">

**Week 03 · Single Agent Creation with Tools**

Built with Python, Agno, Google Gemini and SQLite.

</div>
