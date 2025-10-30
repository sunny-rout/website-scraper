"""
CrewAI Web Scraper Implementation
Multi-agent system for web scraping and analysis
"""

import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import ScrapeWebsiteTool, SeleniumScrapingTool


@CrewBase
class WebScraperCrew:
    """Web Scraper Crew using Gemini"""
    
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
    
    def __init__(self):
        """Initialize with Gemini LLM"""
        gemini_key = os.getenv('GEMINI_API_KEY') or os.getenv('GOOGLE_API_KEY')
        
        if not gemini_key:
            raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY must be set")
        
        # Initialize Gemini LLM
        self.llm = LLM(
            model='gemini/gemini-2.0-flash',
            api_key=gemini_key,
            temperature=0.5
        )

         # Define embedder configuration
        self.embedder_config = {
                "provider": "ollama",
                "config": {
                    "model": "nomic-embed-text"
                }
            }

        # Create memory storage directory
        self.memory_dir = os.getenv('CREWAI_STORAGE_DIR', './memory_storage')
        os.makedirs(self.memory_dir, exist_ok=True)
        
        print(f"✅ Memory storage: {self.memory_dir}")
        
        # Initialize tools
        self.scrape_tool = ScrapeWebsiteTool()
        self.selenium_tool = SeleniumScrapingTool()
        
        print("✅ WebScraperCrew initialized with Gemini")
    
    @agent
    def researcher(self) -> Agent:
        """Create researcher agent"""
        return Agent(
            config=self.agents_config['researcher'],
            tools=[self.scrape_tool, self.selenium_tool],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
            memory=True,
            max_iter=2
        )
    
    @agent
    def data_analyst(self) -> Agent:
        """Create data_analyst agent"""
        return Agent(
            config=self.agents_config['data_analyst'],
            llm=self.llm,
            verbose=True,
            allow_delegation=False,
            memory=False,
            max_iter=2
        )
    
    @task
    def scraping_task(self) -> Task:
        """Define scraping task"""
        return Task(
            config=self.tasks_config['scraping_task'],
            agent=self.researcher(),
            output_file=os.path.join('output', 'scraped_data.json')
        )
    
    @task
    def analysis_task(self) -> Task:
        """Define analysis task"""
        return Task(
            config=self.tasks_config['analysis_task'],
            agent=self.data_analyst(),
            output_file= os.path.join('output', 'analysis_report.md'),
            markdown=True
        )
    
    @crew
    def crew(self) -> Crew:
        """Create the crew"""
        print("🚀 Creating Web Scraper Crew with Gemini LLM...")
        return Crew(
            agents=[self.researcher(), self.data_analyst()],
            tasks=[self.scraping_task(), self.analysis_task()],
            process=Process.sequential,
            verbose=True,
            memory=True,
            planning=True,
            planning_llm=os.getenv('MODEL'),
            embedder={
                "provider": "ollama",
                "config": {
                    "model": os.getenv('EMBEDDINGS_OLLAMA_MODEL_NAME')
                }
            }
        )
