# Quick Setup Guide

## For Beginners - Fastest Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements_qgen.txt
```

### Step 2: Choose Your AI Provider

**Option A: Ollama (Recommended - Free & Local)**
1. Download from https://ollama.ai
2. Install and run: `ollama serve`
3. Pull model: `ollama pull llama2`
4. Create `.env` file:
```
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama2
OPENROUTER_API_KEY=
```

**Option B: OpenRouter (Cloud - Requires API Key)**
1. Get API key from https://openrouter.ai/
2. Create `.env` file:
```
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama2
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

### Step 3: Run the App
```bash
streamlit run question_generator_app.py
```

### Step 4: Use the App
1. Select a topic from sidebar
2. Choose subtopics
3. Click "Generate New Question"
4. Practice and learn!

## Troubleshooting

**"Ollama Unavailable"**
- Run `ollama serve` in a terminal
- Check if http://localhost:11434 is accessible

**"OpenRouter Unavailable"**
- Verify API key in `.env` file
- Check OpenRouter account has credits

**"No questions generating"**
- Ensure at least ONE API is configured
- Check terminal for error messages
- Verify `.env` file exists

## File Structure
```
question_generator_app.py  ← Main app (run this)
question_generator.py      ← AI logic
topics.py                  ← Topics list
.env                       ← Your config (create this)
.env.example              ← Template
requirements_qgen.txt      ← Dependencies
```

That's it! You're ready to generate questions! 🚀
