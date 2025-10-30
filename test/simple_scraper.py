#!/usr/bin/env python3
"""
Simple Web Scraper Test - Phase 1
Tests basic web scraping without CrewAI tools
"""

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
import os
import requests
from bs4 import BeautifulSoup

# Explicitly provide the path to the .env file in the project root
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=dotenv_path)

print("🚀 Phase 5: Testing Basic Web Scraper Agent")

# Initialize Gemini LLM
gemini_llm = LLM(
    model='gemini/gemini-2.0-flash',
    api_key=os.getenv('GEMINI_API_KEY'),
    temperature=0.5
)

# Create a simple scraper agent (no tools yet)
scraper_agent = Agent(
    role='Web Content Analyzer',
    goal='Analyze and summarize web page content provided to you',
    backstory="""You are an expert at analyzing web content. 
    When given HTML or text content, you extract key information and provide clear summaries.""",
    llm=gemini_llm,
    verbose=True
)

# Manually fetch a simple webpage for testing
test_url = 'https://bubble.io/'
print(f"\n📡 Fetching: {test_url}")

try:
    response = requests.get(test_url, timeout=10)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Extract basic content
    title = soup.find('title').get_text() if soup.find('title') else 'No title'
    paragraphs = [p.get_text() for p in soup.find_all('p')]
    
    content_summary = f"""
    Page Title: {title}
    
    Content:
    {' '.join(paragraphs[:3])}
    """
    
    print("✅ Page fetched successfully!")
    print(f"📄 Title: {title}")
    
    # Create task for agent to analyze
    analysis_task = Task(
        description=f"""Analyze this web page content and provide a summary:
        
        {content_summary}
        
        Provide:
        1. Main topic of the page
        2. Key points mentioned
        3. Type of website (blog, documentation, product page, etc.)
        """,
        expected_output='A structured analysis with main topic, key points, and website type',
        agent=scraper_agent
    )
    
    # Create crew
    crew = Crew(
        agents=[scraper_agent],
        tasks=[analysis_task],
        verbose=True
    )
    
    # Run analysis
    print("\n🤖 Agent analyzing content...")
    result = crew.kickoff()
    
    print("\n" + "="*60)
    print("📊 ANALYSIS RESULT:")
    print("="*60)
    print(result)
    print("="*60)
    print("\n✅ Phase 5 Complete: Basic scraper working!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
