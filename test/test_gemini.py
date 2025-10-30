from dotenv import load_dotenv
from crewai import LLM
import os

load_dotenv()

print("🧪 Testing Gemini LLM Connection...")

try:
    # Initialize Gemini LLM
    gemini_llm = LLM(
        model='gemini/gemini-2.0-flash'
    )
    
    print("✅ Gemini LLM initialized successfully!")
    print(f"✅ Model: {gemini_llm.model}")
    
    # Test a simple completion
    from crewai import Agent, Task, Crew
    
    test_agent = Agent(
        role='Test Agent',
        goal='Test Gemini connectivity',
        backstory='A simple test agent',
        llm=gemini_llm,
        verbose=True
    )
    
    test_task = Task(
        description='Say "Hello from Gemini!" and confirm you are working',
        expected_output='A greeting message confirming Gemini is working',
        agent=test_agent
    )
    
    test_crew = Crew(
        agents=[test_agent],
        tasks=[test_task],
        verbose=True
    )
    
    result = test_crew.kickoff()
    print("\n✅ Gemini Test Result:")
    print(result)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
