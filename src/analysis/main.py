#!/usr/bin/env python3
"""
CrewAI Web Scraper - Main Application
"""

import os
import sys
import argparse
from dotenv import load_dotenv
from scraper import WebScraperCrew


def setup_environment():
    """Setup and validate environment"""
    # Explicitly provide the path to the .env file in the project root
    dotenv_path = os.path.join(os.path.dirname(__file__), '..', '..', '.env')
    print(dotenv_path)
    load_dotenv(dotenv_path=dotenv_path)
    
    gemini_key = os.getenv('GEMINI_API_KEY') or os.getenv('GOOGLE_API_KEY')
    
    if not gemini_key:
        print("❌ Error: GEMINI_API_KEY or GOOGLE_API_KEY not found")
        print("Please set your Google Gemini API key in .env file")
        print("\nGet your key from: https://makersuite.google.com/app/apikey")
        sys.exit(1)
    
    print("✅ Environment configured (using Gemini)")


def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(
        description='CrewAI Web Scraper with Google Gemini'
    )
    parser.add_argument(
        '--url',
        type=str,
        required=True,
        help='URL of website to scrape'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default='./output',
        help='Output directory (default: ./output)'
    )
    args = parser.parse_args()
    
    # Setup
    setup_environment()
    
    # Validate URL
    if not args.url.startswith(('http://', 'https://')):
        print("❌ Error: URL must start with http:// or https://")
        sys.exit(1)
    
    print(f"\n🚀 Starting web scraping...")
    print(f"🎯 Target: {args.url}\n")
    
    try:
        # Initialize crew
        scraper_crew = WebScraperCrew()
        
        # Run scraping
        result = scraper_crew.crew().kickoff(
            inputs={'website_url': args.url}
        )
        
        print("\n" + "="*70)
        print("📊 SCRAPING & ANALYSIS COMPLETE")
        print("="*70)
        print(result)
        print("="*70)
        print("\n✅ Success!")
        
    except KeyboardInterrupt:
        print("\n⚠️  Cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
