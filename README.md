# CrewAI Advanced Web Scraper & Analyst

This project demonstrates an advanced, multi-agent web scraping and analysis system built with the CrewAI framework. It utilizes a "Researcher" agent to perform robust web scraping, including a "Data Analyst" agent to process the extracted information and generate insightful reports.

## Features

- **Multi-Agent Collaboration:** A "Researcher" agent scrapes the data, and a "Data Analyst" agent processes it, demonstrating effective task delegation.
- **AI-Powered Analysis:** Integrates with Google's Gemini models to understand, summarize, and analyze the scraped content.
- **Command-Line Interface:** Run the scraper for any URL directly from your terminal.
- **Persistent Memory:** Utilizes CrewAI's memory feature to store and recall information across runs, improving efficiency.
- **Configurable:** Easily configure API keys and models through environment variables.

## Requirements

This project is built with Python 3.10+ and uses `pyproject.toml` for dependency management.

Key dependencies include:

- `crewai` and `crewai[tools]`
- `python-dotenv` for environment management
- `langchain-google-genai` for LLM integration
- `ollama` for local embeddings

You can install all dependencies from the `pyproject.toml` file.

## Setup and Installation

1. **Prerequisites**
    - Make sure you have Git installed to clone the repository.
    - This project uses Python 3.10+.

2. **Clone the Repository**
    Open your terminal and run the following command:

    ```bash
    git clone <your-repository-url>
    cd website-scraper
    ```

3. **Install Dependencies**
    It's recommended to use a virtual environment.

    ```bash
    # Install all dependencies defined in pyproject.toml
    pip install .
    ```

4. **Set up Ollama for Local Embeddings**
    - Install Ollama on your system.
    - Pull the embedding model required for the crew's memory. The project defaults to `nomic-embed-text`.

    ```bash
    ollama pull nomic-embed-text
    ```

    - Ensure the Ollama application is running before starting the crew.

5. **Create a `.env` File**
    Create a file named `.env` in the root directory of the project by copying the example:

    ```bash
    cp .env.example .env
    ```

6. **Get a Google API Key**
    - Go to Google AI Studio.
    - Click **"Create API key"** and copy the generated key.

7. **Configure Environment Variables**
    Add your Google API key to the `.env` file. You can also specify the Ollama embedding model if you are not using the default.

    ```.env
    # Your Google Gemini API Key
    GEMINI_API_KEY="YOUR_API_KEY_HERE"
    
    # Optional: Specify the Ollama model for embeddings
    EMBEDDINGS_OLLAMA_MODEL_NAME="nomic-embed-text"
    ```

## Usage

To run the advanced web scraper and analyst crew, execute the `main.py` script from the `src/analysis` directory with a target URL.

```bash
python src/analysis/main.py --url https://www.example.com
```

The agent will start, scrape the website hardcoded in the `main()` function, and print its progress and the final summary to the console.
