"""
Test Script for Question Generator
Quick test to verify the question generator module works correctly.
"""

import os
from question_generator import QuestionGenerator
from topics import TOPICS_STRUCTURE

def test_question_generator():
    """Test the question generator functionality."""
    
    print("=" * 60)
    print("Question Generator Test Script")
    print("=" * 60)
    
    # Initialize generator
    print("\n1. Initializing Question Generator...")
    generator = QuestionGenerator()
    
    # Check API status
    print("\n2. Checking API Status...")
    status = generator.get_api_status()
    print(f"   Ollama Available: {status['ollama']}")
    print(f"   OpenRouter Available: {status['openrouter']}")
    
    if not status['ollama'] and not status['openrouter']:
        print("\n❌ ERROR: No API available!")
        print("   Please configure either Ollama or OpenRouter in .env file")
        print("   See SETUP_GUIDE.md for instructions")
        return
    
    # Test question generation
    print("\n3. Testing Question Generation...")
    print("   Topic: Programming")
    print("   Subtopics: Python Basics, Functions")
    
    question = generator.generate_question(
        main_topic="Programming",
        subtopics=["Python Basics", "Functions"]
    )
    
    if question:
        print("\n✅ Question Generated Successfully!")
        print("\n" + "=" * 60)
        print("QUESTION:")
        print(question['question'])
        print("\n" + "-" * 60)
        
        if question.get('hint'):
            print("HINT:")
            print(question['hint'])
            print("\n" + "-" * 60)
        
        if question.get('answer'):
            print("ANSWER:")
            print(question['answer'])
            print("\n" + "-" * 60)
        
        print(f"\nMetadata:")
        print(f"  Topic: {question['topic']}")
        print(f"  Subtopic: {question['subtopic']}")
        print(f"  Source: {question['source']}")
        print("=" * 60)
    else:
        print("\n❌ Failed to generate question")
        print("   Check your API configuration and try again")
    
    print("\n4. Available Topics:")
    for topic, subtopics in TOPICS_STRUCTURE.items():
        print(f"\n   {topic}:")
        for subtopic in subtopics:
            print(f"      - {subtopic}")
    
    print("\n" + "=" * 60)
    print("Test Complete!")
    print("=" * 60)
    print("\nTo run the full application:")
    print("  streamlit run question_generator_app.py")
    print()

if __name__ == "__main__":
    test_question_generator()
