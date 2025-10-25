# CrewAI Website Scraper & Summarizer

This project demonstrates a simple but powerful web scraping agent built with the [CrewAI](https://www.crewai.com/) framework. The agent uses the `ScrapeWebsiteTool` to extract content from a given URL and then leverages a Google Gemini language model to provide a comprehensive summary.

## Features

- **Autonomous Agent:** Utilizes a CrewAI agent to perform tasks.
- **Web Scraping:** Employs `ScrapeWebsiteTool` for efficient and easy web content extraction.
- **AI-Powered Summarization:** Integrates with Google's Gemini models to understand and summarize the scraped content.
- **Configurable:** Easily configure the API key and model through environment variables.

## Requirements

This project requires Python 3.8+ and the following packages:

- `crewai`
- `crewai-tools`
- `python-dotenv`
- `google-generativeai`

You can install them all at once using the provided `requirements.txt` file (if you create one) or individually.

```bash
pip install crewai crewai-tools python-dotenv google-generativeai
```

## Setup and Installation

1.  **Clone the Repository** (if it's in a git repo)
    ```bash
    git clone <your-repository-url>
    cd website-scraper
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt 
    # Or install manually as shown above
    ```

3.  **Create a `.env` File**
    Create a file named `.env` in the root directory of the project.

4.  **Get a Google API Key**
    - Go to Google AI Studio.
    - Click **"Create API key"** and copy the generated key.

5.  **Configure Environment Variables**
    Add your Google API key to the `.env` file. You can also optionally specify a different model.

    ```.env
    GOOGLE_API_KEY="YOUR_API_KEY_HERE"
    
    # Optional: Specify a different Gemini model compatible with litellm
    # MODEL="gemini/gemini-1.5-pro-latest"
    ```

## Usage

To run the web scraper, execute the main Python script from your terminal:

```bash
python src/beginner/web_scraper.py
```

The agent will start, scrape the website hardcoded in the `main()` function, and print its progress and the final summary to the console.
