"""
Question Generator Module
Handles AI-powered question generation using Ollama and OpenRouter APIs.
"""

import os
import random
import requests
import json
from typing import Dict, List, Optional

class QuestionGenerator:
    """
    Generates practice questions using AI models.
    Tries Ollama first, falls back to OpenRouter if unavailable.
    """
    
    def __init__(self):
        """Initialize the question generator with API configurations."""
        # Ollama configuration (local or cloud)
        self.ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434')
        self.ollama_model = os.getenv('OLLAMA_MODEL', 'llama2')
        
        # OpenRouter configuration (fallback)
        self.openrouter_api_key = os.getenv('OPENROUTER_API_KEY', '')
        self.openrouter_url = 'https://openrouter.ai/api/v1/chat/completions'
        self.openrouter_model = os.getenv('OPENROUTER_MODEL', 'meta-llama/llama-3.1-8b-instruct:free')
        
        # Track which API is available
        self.ollama_available = self._check_ollama_availability()
        self.openrouter_available = bool(self.openrouter_api_key)
    
    def _check_ollama_availability(self) -> bool:
        """
        Check if Ollama API is available.
        
        Returns:
            bool: True if Ollama is accessible, False otherwise
        """
        try:
            response = requests.get(f"{self.ollama_url}/api/tags", timeout=3)
            return response.status_code == 200
        except Exception:
            return False
    
    def get_api_status(self) -> Dict[str, bool]:
        """
        Get the status of both APIs.
        
        Returns:
            Dict with 'ollama' and 'openrouter' availability status
        """
        # Recheck Ollama availability
        self.ollama_available = self._check_ollama_availability()
        
        return {
            'ollama': self.ollama_available,
            'openrouter': self.openrouter_available
        }
    
    def _generate_with_ollama(self, prompt: str) -> Optional[str]:
        """
        Generate question using Ollama API.
        
        Args:
            prompt: The prompt to send to the AI model
            
        Returns:
            Generated text or None if failed
        """
        try:
            url = f"{self.ollama_url}/api/generate"
            payload = {
                "model": self.ollama_model,
                "prompt": prompt,
                "stream": False
            }
            
            response = requests.post(url, json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                return result.get('response', '').strip()
            else:
                print(f"Ollama API error: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"Ollama generation error: {str(e)}")
            return None
    
    def _generate_with_openrouter(self, prompt: str) -> Optional[str]:
        """
        Generate question using OpenRouter API.
        
        Args:
            prompt: The prompt to send to the AI model
            
        Returns:
            Generated text or None if failed
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.openrouter_api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": self.openrouter_model,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
            
            response = requests.post(
                self.openrouter_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content'].strip()
            else:
                print(f"OpenRouter API error: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"OpenRouter generation error: {str(e)}")
            return None
    
    def _create_prompt(self, main_topic: str, subtopic: str) -> str:
        """
        Create a prompt for question generation.
        
        Args:
            main_topic: The main topic category
            subtopic: The specific subtopic
            
        Returns:
            Formatted prompt string
        """
        prompt = f"""Generate a practice question for students learning {main_topic}, specifically focusing on {subtopic}.

Requirements:
- Create ONE clear, well-structured question
- The question should be educational and test understanding
- Include a brief hint (optional)
- Include the answer
- Make it challenging but fair

Format your response EXACTLY as follows:
QUESTION: [your question here]
HINT: [optional hint here, or write "None"]
ANSWER: [the answer here]

Topic: {main_topic}
Subtopic: {subtopic}

Generate the question now:"""
        
        return prompt
    
    def _parse_response(self, response: str, main_topic: str, subtopic: str) -> Optional[Dict]:
        """
        Parse the AI response into structured question data.
        
        Args:
            response: Raw AI response text
            main_topic: The main topic
            subtopic: The subtopic
            
        Returns:
            Dictionary with question data or None if parsing failed
        """
        try:
            # Extract question, hint, and answer from response
            question = ""
            hint = ""
            answer = ""
            
            lines = response.split('\n')
            current_section = None
            
            for line in lines:
                line = line.strip()
                
                if line.startswith('QUESTION:'):
                    current_section = 'question'
                    question = line.replace('QUESTION:', '').strip()
                elif line.startswith('HINT:'):
                    current_section = 'hint'
                    hint = line.replace('HINT:', '').strip()
                elif line.startswith('ANSWER:'):
                    current_section = 'answer'
                    answer = line.replace('ANSWER:', '').strip()
                elif current_section and line:
                    # Continue previous section
                    if current_section == 'question':
                        question += ' ' + line
                    elif current_section == 'hint':
                        hint += ' ' + line
                    elif current_section == 'answer':
                        answer += ' ' + line
            
            # Clean up
            question = question.strip()
            hint = hint.strip() if hint and hint.lower() != 'none' else None
            answer = answer.strip()
            
            # Validate
            if not question:
                # Fallback: use entire response as question
                question = response.strip()
            
            return {
                'question': question,
                'hint': hint,
                'answer': answer,
                'topic': main_topic,
                'subtopic': subtopic,
                'difficulty': 'Medium',
                'source': 'AI'
            }
            
        except Exception as e:
            print(f"Parsing error: {str(e)}")
            return None
    
    def generate_question(self, main_topic: str, subtopics: List[str]) -> Optional[Dict]:
        """
        Generate a random question for the given topic and subtopics.
        
        Args:
            main_topic: The main topic category
            subtopics: List of subtopics to choose from
            
        Returns:
            Dictionary containing question data or None if generation failed
        """
        if not subtopics:
            return None
        
        # Randomly select a subtopic
        subtopic = random.choice(subtopics)
        
        # Create prompt
        prompt = self._create_prompt(main_topic, subtopic)
        
        # Try Ollama first
        response = None
        source = None
        
        if self.ollama_available:
            print("Attempting to generate with Ollama...")
            response = self._generate_with_ollama(prompt)
            source = "Ollama"
        
        # Fallback to OpenRouter if Ollama failed
        if not response and self.openrouter_available:
            print("Falling back to OpenRouter...")
            response = self._generate_with_openrouter(prompt)
            source = "OpenRouter"
        
        # Parse and return
        if response:
            question_data = self._parse_response(response, main_topic, subtopic)
            if question_data:
                question_data['source'] = source
                return question_data
        
        return None
    
    def generate_mcq_question(self, main_topic: str, subtopics: List[str]) -> Optional[Dict]:
        """
        Generate a multiple-choice question with 4 options.
        
        Args:
            main_topic: The main topic category
            subtopics: List of subtopics to choose from
            
        Returns:
            Dictionary containing MCQ data with options and correct answer
        """
        if not subtopics:
            return None
        
        # Randomly select a subtopic
        subtopic = random.choice(subtopics)
        
        # Create MCQ-specific prompt
        prompt = f"""Generate a multiple-choice question for students learning {main_topic}, specifically focusing on {subtopic}.

Requirements:
- Create ONE clear, well-structured multiple-choice question
- Provide exactly 4 options labeled A, B, C, and D
- Make sure only ONE option is correct
- Make the question educational and test understanding
- Include realistic distractors (wrong answers that seem plausible)

Format your response EXACTLY as follows:
QUESTION: [your question here]
A: [option A]
B: [option B]
C: [option C]
D: [option D]
CORRECT: [the letter of the correct answer: A, B, C, or D]

Topic: {main_topic}
Subtopic: {subtopic}

Generate the MCQ now:"""
        
        # Try Ollama first
        response = None
        source = None
        
        if self.ollama_available:
            print("Attempting to generate MCQ with Ollama...")
            response = self._generate_with_ollama(prompt)
            source = "Ollama"
        
        # Fallback to OpenRouter if Ollama failed
        if not response and self.openrouter_available:
            print("Falling back to OpenRouter for MCQ...")
            response = self._generate_with_openrouter(prompt)
            source = "OpenRouter"
        
        # Parse MCQ response
        if response:
            mcq_data = self._parse_mcq_response(response, main_topic, subtopic)
            if mcq_data:
                mcq_data['source'] = source
                return mcq_data
        
        return None
    
    def _parse_mcq_response(self, response: str, main_topic: str, subtopic: str) -> Optional[Dict]:
        """
        Parse the AI response into structured MCQ data.
        
        Args:
            response: Raw AI response text
            main_topic: The main topic
            subtopic: The subtopic
            
        Returns:
            Dictionary with MCQ data or None if parsing failed
        """
        try:
            question = ""
            options = {}
            correct_answer = ""
            
            lines = response.split('\n')
            
            for line in lines:
                line = line.strip()
                
                if line.startswith('QUESTION:'):
                    question = line.replace('QUESTION:', '').strip()
                elif line.startswith('A:'):
                    options['A'] = line.replace('A:', '').strip()
                elif line.startswith('B:'):
                    options['B'] = line.replace('B:', '').strip()
                elif line.startswith('C:'):
                    options['C'] = line.replace('C:', '').strip()
                elif line.startswith('D:'):
                    options['D'] = line.replace('D:', '').strip()
                elif line.startswith('CORRECT:'):
                    correct_answer = line.replace('CORRECT:', '').strip().upper()
            
            # Validate we have all required parts
            if not question or len(options) != 4 or not correct_answer:
                print(f"Incomplete MCQ data. Question: {bool(question)}, Options: {len(options)}, Correct: {bool(correct_answer)}")
                return None
            
            # Format options as full text
            option_list = [
                f"A: {options['A']}",
                f"B: {options['B']}",
                f"C: {options['C']}",
                f"D: {options['D']}"
            ]
            
            # Get the correct answer text
            correct_answer_text = f"{correct_answer}: {options.get(correct_answer, '')}"
            
            return {
                'question': question,
                'options': option_list,
                'correct_answer': correct_answer_text,
                'topic': main_topic,
                'subtopic': subtopic,
                'difficulty': 'Medium'
            }
            
        except Exception as e:
            print(f"MCQ parsing error: {str(e)}")
            return None

