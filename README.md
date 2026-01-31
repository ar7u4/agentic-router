# Context-Aware AI Switcher

An intelligent multi-agent system that analyzes your request and routes it to specialized AI agents (UI Designer, Copywriter, Visual Designer) to build complex outputs like websites.

## 🚀 Getting Started

### 1. Prerequisites
You need a **Google Gemini API Key**.
- Get one here: [Google AI Studio](https://aistudio.google.com/app/apikey)

### 2. Configuration
Create a `.env` file in this directory (`multi-agent/.env`).

**Option A: Google Gemini (Default)**
```ini
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_gemini_key
MODEL_NAME=gemini-2.0-flash
```

**Option B: DeepSeek**
```ini
LLM_PROVIDER=deepseek
OPENAI_API_KEY=your_deepseek_key
OPENAI_BASE_URL=https://api.deepseek.com
MODEL_NAME=deepseek-chat
```

**Option C: OpenAI**
```ini
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your_openai_key
MODEL_NAME=gpt-4o
```

### 3. Installation
Install the dependencies:
```bash
pip install -r requirements.txt
```

### 4. Running the Agent
Start the interactive CLI:
```bash
python main.py
```

## 💡 Usage Examples

Once the agent is running, try these prompts:

**1. Create a Landing Page (Full Router Demo)**
> "Create a modern landing page for a startup called 'Nebula' that sells personal flying cars. It should have a dark theme and look futuristic."

*   **What happens:**
    *   **Classifier** detects `web_page` intent.
    *   **Router** dispatches `ui_agent` (for HTML) and `content_agent` (for text).
    *   **Synthesizer** combines them into `output.html`.

**2. Write a Blog Post (Single Agent)**
> "Write a LinkedIn post about the future of AI agents."

*   **What happens:**
    *   **Classifier** detects `text_generation`.
    *   **Router** dispatches only `content_agent`.

**3. Design Concept**
> "Describe a logo for an organic coffee shop."

*   **What happens:**
    *   **Router** dispatches `design_agent` or `content_agent`.

## 📂 Project Structure
- `main.py`: The entry point.
- `core/`: Brain of the system (Classifier, Router).
- `agents/`: Specialist capabilities (UI, Content).
- `models/`: Data structures.
