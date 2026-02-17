# 📚 AI-Powered Question Generator

A Streamlit application that generates random practice questions for students using AI models (Ollama and OpenRouter).

## ✨ Features

- 🎯 **Topic Selection**: Choose from 8 main topics with multiple subtopics each
- 🤖 **AI-Powered**: Uses Ollama (primary) and OpenRouter (fallback) for question generation
- 📝 **Dynamic Questions**: No hardcoded questions - all generated on-the-fly
- 💡 **Hints & Answers**: Each question includes optional hints and answers
- 📊 **Session Tracking**: Track how many questions you've generated
- 🎨 **Beautiful UI**: Modern, gradient-based design with smooth interactions
- ⚡ **Error Handling**: Graceful fallback if APIs are unavailable

## 📋 Topics Available

- **Programming**: Python Basics, Functions, OOP, File Handling, etc.
- **Data Science**: NumPy, Pandas, Visualization, Machine Learning, etc.
- **Web Development**: HTML/CSS, JavaScript, APIs, Databases, etc.
- **Algorithms & Data Structures**: Arrays, Trees, Sorting, Dynamic Programming, etc.
- **Database Management**: SQL, Joins, Indexing, NoSQL, etc.
- **Mathematics**: Algebra, Calculus, Probability, Statistics, etc.
- **Computer Networks**: OSI Model, TCP/IP, HTTP, DNS, etc.
- **Operating Systems**: Process Management, Memory, File Systems, etc.

## 🚀 Installation

### 1. Install Dependencies

```bash
pip install -r requirements_qgen.txt
```

### 2. Set Up Environment Variables

Copy the example environment file:

```bash
copy .env.example .env
```

Edit `.env` and configure your API settings:

```env
# Ollama Configuration (Primary - Free & Local)
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama2

# OpenRouter Configuration (Fallback - Requires API Key)
OPENROUTER_API_KEY=your_api_key_here
OPENROUTER_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

### 3. Set Up Ollama (Recommended)

**Option A: Local Installation**

1. Download Ollama from [ollama.ai](https://ollama.ai)
2. Install and run: `ollama serve`
3. Pull a model: `ollama pull llama2`

**Option B: Use Ollama Cloud**

Update `OLLAMA_URL` in `.env` to your Ollama cloud endpoint.

### 4. Alternative: Use OpenRouter

If you don't want to use Ollama:

1. Get an API key from [OpenRouter](https://openrouter.ai/)
2. Add it to `.env` as `OPENROUTER_API_KEY`
3. The app will automatically use OpenRouter if Ollama is unavailable

## 🎮 How to Run

```bash
streamlit run question_generator_app.py
```

The application will open in your browser at `http://localhost:8501`

## 📖 How to Use

1. **Select a Topic**: Choose a main topic from the sidebar dropdown
2. **Choose Subtopics**: Select specific subtopics or check "Select All"
3. **Generate Questions**: Click "Generate New Question" button
4. **Practice**: Read the question and try to answer it
5. **Get Help**: Expand "Need a Hint?" if you're stuck
6. **Check Answer**: Expand "View Answer" to see the solution

## 🏗️ Project Structure

```
.
├── question_generator_app.py    # Main Streamlit application
├── question_generator.py        # AI question generation logic
├── topics.py                    # Topics and subtopics structure
├── requirements_qgen.txt        # Python dependencies
├── .env.example                 # Environment variables template
└── README_QGEN.md              # This file
```

## 🔧 Configuration

### Ollama Settings

- `OLLAMA_URL`: URL of your Ollama instance (default: `http://localhost:11434`)
- `OLLAMA_MODEL`: Model to use (default: `llama2`, alternatives: `llama3`, `mistral`, etc.)

### OpenRouter Settings

- `OPENROUTER_API_KEY`: Your OpenRouter API key
- `OPENROUTER_MODEL`: Model to use (default: `meta-llama/llama-3.1-8b-instruct:free`)

### Available OpenRouter Models

- `meta-llama/llama-3.1-8b-instruct:free` (Free)
- `google/gemini-flash-1.5` (Paid)
- `anthropic/claude-3-haiku` (Paid)

## 🎨 Customization

### Adding New Topics

Edit `topics.py` and add your topics:

```python
TOPICS_STRUCTURE["Your Topic"] = [
    "Subtopic 1",
    "Subtopic 2",
    "Subtopic 3"
]
```

### Changing UI Colors

Edit the CSS in `question_generator_app.py` (lines 20-100) to customize colors and styling.

## 🐛 Troubleshooting

### "Ollama Unavailable" Warning

- Make sure Ollama is running: `ollama serve`
- Check if the URL in `.env` is correct
- Try pulling the model: `ollama pull llama2`

### "OpenRouter Unavailable" Warning

- Verify your API key is correct in `.env`
- Check your OpenRouter account has credits
- Ensure `.env` file is in the same directory as the app

### Questions Not Generating

- Check API status in the sidebar
- Ensure at least one API (Ollama or OpenRouter) is configured
- Check terminal for error messages
- Verify internet connection for OpenRouter

### Import Errors

```bash
pip install -r requirements_qgen.txt --upgrade
```

## 📝 Code Comments

The code is heavily commented for educational purposes:

- **question_generator_app.py**: UI logic and Streamlit components
- **question_generator.py**: AI integration and question generation
- **topics.py**: Data structure for topics

## 🔐 Security Notes

- Never commit your `.env` file to version control
- Keep your OpenRouter API key private
- Use environment variables for all sensitive data

## 🚀 Performance Tips

- **Ollama** is faster and free (recommended for local use)
- **OpenRouter** is more reliable but requires API key
- First question generation may take 5-10 seconds
- Subsequent questions are usually faster

## 📄 License

Free to use for educational purposes.

## 🤝 Contributing

Feel free to:
- Add more topics in `topics.py`
- Improve question prompts in `question_generator.py`
- Enhance UI in `question_generator_app.py`

## 💡 Tips for Best Results

1. **Use Ollama locally** for unlimited free questions
2. **Select specific subtopics** for focused practice
3. **Try different difficulty levels** by modifying the prompt
4. **Save interesting questions** for later review

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify your `.env` configuration
3. Check API status in the sidebar
4. Review terminal output for errors

---

**Built with ❤️ using Streamlit | Powered by AI**
