# LLM Orchestration Project with LangChain and Gemini

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-1.2%2B-1C3C3C?logo=langchain&logoColor=white)](https://www.langchain.com/)
[![Gemini](https://img.shields.io/badge/Google-Gemini-8E75B2?logo=google&logoColor=white)](https://ai.google.dev/)
[![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)](https://docs.astral.sh/uv/)

This project demonstrates the creation of a **ReAct orchestrator agent** using LangChain and Google's Gemini language model. The agent reasons about a user's request and dynamically picks the right tool for the job — analyzing an image or explaining a concept — instead of hard-coding the workflow.

## Table of Contents

- [How it works](#how-it-works)
- [Technologies used](#technologies-used)
- [Project structure](#project-structure)
- [What was covered](#what-was-covered)
- [How to run](#how-to-run)
- [License](#license)

## How it works

```
                        ┌─────────────────────────┐
                        │   OrchestratorAgent      │
                        │  (create_react_agent)    │
                        └────────────┬─────────────┘
                                     │ decides which tool to use
                 ┌───────────────────┴───────────────────┐
                 ▼                                        ▼
      ┌─────────────────────┐                 ┌───────────────────────┐
      │  ImageAnalyzerTool   │                 │    ExplainerTool      │
      │  (Gemini Vision)     │                 │   (Maritaca Sabiá)    │
      └─────────────────────┘                 └───────────────────────┘
```

The agent is built with LangChain's `create_react_agent` and the [`hwchase17/react`](https://smith.langchain.com/hub/hwchase17/react) prompt from LangChain Hub. Given a natural-language request, it reasons step by step, selects the appropriate tool, and returns a structured response.

## Technologies used

- **Python 3.12**
- **LangChain**: framework for building applications powered by language models.
- **Google Gemini**: Google's language model (specifically `gemini-2.5-flash`), used for both reasoning and image analysis.
- **Maritaca Sabiá**: used by the explainer tool for didactic, plain-language explanations.
- **python-dotenv**: for managing API keys via environment variables.
- **uv**: fast Python package and project manager.

## Project structure

```
.
├── main.py                   # Entry point with usage examples
├── orchestrator.py           # OrchestratorAgent — wires the LLM, tools and ReAct prompt
├── image_analyzer_tool.py    # Tool: analyzes an image and extracts structured details
├── explainer_tool.py         # Tool: explains a topic in a didactic way
├── image_details_model.py    # Pydantic schema for the image analysis output
├── my_helper.py               # Image encoding helper (base64)
├── my_keys.py                 # Loads API keys from environment variables
├── my_models.py                # Model name constants (Gemini / Maritaca)
└── data/
    └── example_chart.jpg     # Sample image used in main.py
```

## What was covered

- **Creating an orchestrator agent**: `orchestrator.py` centralizes the agent logic, using LangChain's `create_react_agent`.
- **Defining and using tools**:
    - `image_analyzer_tool.py`: a custom tool that analyzes an image and returns a structured summary (title, description, and labels) parsed with a Pydantic model.
    - `explainer_tool.py`: a tool that explains a given topic, framed as a teacher answering a student's question.
- **Integration with the Gemini API**: the connection to the Gemini model is made through the `langchain-google-genai` library.
- **Structured output parsing**: `image_details_model.py` defines the schema used to parse the LLM's response into a predictable JSON structure.
- **Task execution**: `main.py` shows examples of how to invoke the agent to perform different tasks, such as analyzing a local image and requesting an explanation.

## How to run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/carvalhocaio/python-gemini-orchestrating-llms-langchain
   cd python-gemini-orchestrating-llms-langchain
   ```

2. **Create a virtual environment and install the dependencies with uv:**
   ```bash
   uv venv
   source .venv/bin/activate
   uv sync
   ```
   > **Note:** `uv sync` syncs the dependencies from `pyproject.toml` with the virtual environment.

3. **Set up your API keys:**
   - Create a file named `.env` in the project root.
   - Add your Gemini API key to the file. You can generate one at [Google AI Studio](https://aistudio.google.com/app/apikey).
     ```env
     GEMINI_API_KEY="YOUR_API_KEY_HERE"
     ```
   - The explainer tool uses the Maritaca API. Generate your key at [Maritaca AI](https://maritaca.ai/).
     ```env
     MARITACA_API_KEY="YOUR_API_KEY_HERE"
     ```
   - The `my_keys.py` file is already set up to read these environment variables.

4. **Run the project:**
   ```bash
   python main.py
   ```
   You'll see console output of the agent analyzing the `data/example_chart.jpg` image, followed by an explanation of what conditional branching is.

## License

This project is intended for educational purposes.
