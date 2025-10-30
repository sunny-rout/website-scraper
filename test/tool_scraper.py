#!/usr/bin/env python3
"""
Tool-Based Web Scraper - Phase 2
Uses CrewAI's built-in scraping tools
"""

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
from crewai_tools import ScrapeWebsiteTool
import os

# Explicitly provide the path to the .env file in the project root
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=dotenv_path)

print("🚀 Phase 6: Testing CrewAI Scraping Tools")

# Initialize Gemini LLM
gemini_llm = LLM(
    model='gemini/gemini-2.0-flash',
    api_key=os.getenv('GEMINI_API_KEY'),
    temperature=0.5
)

# Initialize scraping tool
print("🛠️  Initializing scraping tool...")
scrape_tool = ScrapeWebsiteTool()

# Create scraper agent WITH tool
scraper_agent = Agent(
    role='Professional Web Scraper',
    goal='Extract comprehensive information from websites',
    backstory="""You are an expert web scraper with deep knowledge of HTML structure.
    You use web scraping tools to gather accurate information from websites.""",
    tools=[scrape_tool],
    llm=gemini_llm,
    verbose=True,
    allow_delegation=False
)

# Create scraping task
scraping_task = Task(
    description="""Scrape the website https://bubble.io/ and extract:
    1. Page title
    2. All headings (H1, H2)
    3. Main paragraph content
    4. Any links found
    
    Provide a well-structured summary of the content.""",
    expected_output="""A structured report containing:
    - Page title
    - List of headings
    - Summary of main content
    - List of links found""",
    agent=scraper_agent
)

# Create crew
crew = Crew(
    agents=[scraper_agent],
    tasks=[scraping_task],
    verbose=True
)

try:
    print("\n🤖 Starting scraping operation...")
    result = crew.kickoff()
    
    print("\n" + "="*60)
    print("📊 SCRAPING RESULT:")
    print("="*60)
    print(result)
    print("="*60)
    print("\n✅ Phase 6 Complete: Tool-based scraping working!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
