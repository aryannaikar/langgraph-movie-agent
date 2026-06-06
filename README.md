# LangGraph Movie Agent

This is an autonomous AI-powered movie generation pipeline built with **LangGraph** and **LangChain**. It uses a team of specialized AI agents to collaboratively write, cast, critique, and edit a movie script based on a simple prompt. The intelligence is powered by the **NVIDIA NIM API** (`meta/llama-3.1-8b-instruct`) for rapid and high-quality inference.

## 🎬 Agent Workflow

The project implements a stateful cyclical graph of AI agents:
1. **Director**: Takes a short movie idea and expands it into a 4-5 scene outline.
2. **Writer**: Converts the outline into a full, detailed story.
3. **Casting Director**: Analyzes the roles needed and searches the web (using Tavily) to cast real Bollywood actors for the roles.
4. **Critic**: Reviews the story and casting, giving it a score out of 10.
5. **Editor**: If the score is below 8, the Editor refines the story based on the Critic's feedback, and sends it back to the Critic in a loop until the score reaches the quality threshold.

## 🛠️ Tech Stack
- **LangChain & LangGraph**: For structuring the multi-agent workflow and state management.
- **NVIDIA AI Endpoints**: Uses `ChatNVIDIA` for LLM inference.
- **Tavily API**: Used by the casting agent to search the live web for appropriate actors.

## 🚀 Setup & Usage
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install langchain langchain-nvidia-ai-endpoints langgraph python-dotenv tavily-python
   ```
3. Set your API keys in a `.env` file:
   ```env
   NVIDIA_API_KEY=your_nvidia_key
   TAVILY_API_KEY=your_tavily_key
   ```
4. Run the workflow:
   ```bash
   python main.py
   ```
