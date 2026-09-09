# LLM Orchestration Project with LangChain and Gemini

This project demonstrates the creation of an orchestrator agent using LangChain and Google's Gemini language model. The agent is able to use different tools to perform tasks, such as image analysis and concept explanations.

## Technologies Used

- **Python 3.12**
- **LangChain**: Framework for building applications with language models.
- **Google Gemini**: Google's language model (specifically `gemini-flash`).
- **python-dotenv**: For managing API keys via environment variables.

## What was covered

- **Creating an orchestrator agent**: `orchestrator.py` centralizes the agent logic, using LangChain's `create_react_agent`.
- **Defining and using tools**:
    - `image_analyzer_tool.py`: A custom tool for analyzing image content.
    - `explainer_tool.py`: A tool for providing explanations about a given subject.
- **Integration with the Gemini API**: The connection to the Gemini model is made through the `langchain-google-genai` library.
- **Task execution**: `main.py` shows examples of how to invoke the agent to perform different tasks, such as analyzing a local image and requesting an explanation.

## How to run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/carvalhocaio/python-gemini-orchestrating-llms-langchain
   cd python-gemini-orchestrating-llms-langchain
   ```

2. **Create a virtual environment and install the dependencies with UV:**
   ```bash
   uv venv
   source .venv/bin/activate
   uv sync
   ```
   *Note: The `uv sync` command syncs the dependencies from `pyproject.toml` with the virtual environment.*

3. **Set up your API keys:**
   - Create a file named `.env` in the project root.
   - Add your Gemini API key to the file. You can generate a key at [Google AI Studio](https://aistudio.google.com/app/apikey).
     ```
     GEMINI_API_KEY="YOUR_API_KEY_HERE"
     ```
   - The project currently only uses the Gemini API. If you want to extend it to other models, such as Maritaca's, you can add the corresponding key here. Generate your key at [Maritaca AI](https://maritaca.ai/).
     ```
     MARITACA_API_KEY="YOUR_API_KEY_HERE"
     ```
   - The `my_keys.py` file is set up to read these environment variables.

4. **Run the project:**
   The `main.py` file contains usage examples for the agent. To run it:
   ```bash
   python main.py
   ```

   You'll see console output of the agent analyzing the `data/example_chart.jpg` image, followed by an explanation of what conditional branching is.
