#!/usr/bin/env python3
"""
Test CrewAI Memory Functionality
"""

from dotenv import load_dotenv
from src.analysis.scraper import WebScraperCrew
import os

# Explicitly provide the path to the .env file in the project root
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=dotenv_path)

def test_memory_persistence():
    """Test that memory persists across runs"""
    print("="*60)
    print("🧪 Testing CrewAI Memory with Gemini")
    print("="*60)
    
    # First run - should create new memories
    print("\n📝 First Run: Creating memories...")
    crew = WebScraperCrew()
    result1 = crew.crew().kickoff(
        inputs={'website_url': 'https://example.com'}
    )
    print("✅ First run complete")
    
    # Second run - should use existing memories
    print("\n🔄 Second Run: Using existing memories...")
    crew2 = WebScraperCrew()
    result2 = crew2.crew().kickoff(
        inputs={'website_url': 'https://example.com'}
    )
    print("✅ Second run complete")
    
    # Check memory directory
    memory_dir = os.getenv('CREWAI_STORAGE_DIR', './memory_storage')
    if os.path.exists(memory_dir):
        files = os.listdir(memory_dir)
        print(f"\n📂 Memory files created: {len(files)}")
        for file in files:
            print(f"   - {file}")
    
    print("\n✅ Memory test complete!")

if __name__ == "__main__":
    test_memory_persistence()
