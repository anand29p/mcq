"""
AI-Powered MCQ Quiz Application
A Streamlit app that generates 10 multiple-choice questions using AI models.
"""

import streamlit as st
import os
from dotenv import load_dotenv
from question_generator import QuestionGenerator
from topics import TOPICS_STRUCTURE

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI MCQ Quiz",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for vibrant styling
st.markdown("""
<style>
    /* Main container styling */
    .stApp {
        background: linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 50%, #45B7D1 100%);
    }
    
    /* Title styling */
    .app-title {
        text-align: center;
        font-size: 3.5rem;
        font-weight: bold;
        background: linear-gradient(135deg, #FF6B6B, #FFE66D, #4ECDC4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .app-subtitle {
        text-align: center;
        color: white;
        font-size: 1.4rem;
        margin-bottom: 2rem;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
    
    /* Question card */
    .question-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.95), rgba(255,255,255,0.85));
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
        margin: 1.5rem 0;
        border-left: 6px solid #FF6B6B;
        transition: transform 0.3s ease;
    }
    
    .question-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 50px rgba(0, 0, 0, 0.3);
    }
    
    /* Question number badge */
    .question-number {
        display: inline-block;
        background: linear-gradient(135deg, #FF6B6B, #FF8E53);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 50px;
        font-weight: bold;
        font-size: 1.1rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
    }
    
    /* Question text */
    .question-text {
        font-size: 1.2rem;
        line-height: 1.8;
        color: #2C3E50;
        font-weight: 500;
        margin: 1rem 0;
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #FF6B6B, #FF8E53);
        color: white;
        border: none;
        padding: 1rem 2rem;
        border-radius: 15px;
        font-weight: bold;
        font-size: 1.3rem;
        transition: all 0.3s ease;
        box-shadow: 0 6px 20px rgba(255, 107, 107, 0.4);
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 30px rgba(255, 107, 107, 0.6);
        background: linear-gradient(135deg, #FF8E53, #FF6B6B);
    }
    
    /* Score display */
    .score-display {
        background: linear-gradient(135deg, #FFE66D, #FF6B6B);
        color: white;
        padding: 2rem;
        border-radius: 25px;
        text-align: center;
        font-size: 2rem;
        font-weight: bold;
        margin: 2rem 0;
        box-shadow: 0 10px 40px rgba(255, 230, 109, 0.5);
    }
    
    /* Correct answer highlight */
    .correct-answer {
        background: linear-gradient(135deg, #51CF66, #40C057);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        font-weight: bold;
    }
    
    /* Wrong answer highlight */
    .wrong-answer {
        background: linear-gradient(135deg, #FF6B6B, #FA5252);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        font-weight: bold;
    }
    
    /* Radio button styling */
    .stRadio > label {
        font-size: 1.1rem;
        color: #2C3E50;
        font-weight: 500;
    }
    
    /* Progress indicator */
    .progress-text {
        text-align: center;
        color: white;
        font-size: 1.2rem;
        font-weight: bold;
        margin: 1rem 0;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'quiz_state' not in st.session_state:
    st.session_state.quiz_state = 'setup'  # setup, taking_quiz, results
    st.session_state.questions = []
    st.session_state.user_answers = {}
    st.session_state.score = 0
    st.session_state.selected_topic = None
    st.session_state.selected_subtopics = []
    st.session_state.question_generator = QuestionGenerator()

# Sidebar - Topic Selection & Stats
with st.sidebar:
    st.markdown("### 📚 Quiz Configuration")
    
    # Main topic selection
    main_topics = list(TOPICS_STRUCTURE.keys())
    selected_main_topic = st.selectbox(
        "Main Topic",
        options=main_topics,
        index=0 if main_topics else None
    )
    
    # Subtopic selection
    if selected_main_topic:
        st.markdown("#### Subtopics")
        subtopics = TOPICS_STRUCTURE[selected_main_topic]
        
        # "Select All" checkbox
        select_all = st.checkbox("Select All Subtopics", value=True)
        
        if select_all:
            selected_subtopics = subtopics.copy()
        else:
            selected_subtopics = []
            for subtopic in subtopics:
                if st.checkbox(subtopic, value=False, key=f"subtopic_{subtopic}"):
                    selected_subtopics.append(subtopic)
        
        # Update session state
        st.session_state.selected_topic = selected_main_topic
        st.session_state.selected_subtopics = selected_subtopics
    
    st.markdown("---")
    
    # API Status
    st.markdown("### 🔌 API Status")
    api_status = st.session_state.question_generator.get_api_status()
    
    if api_status['ollama']:
        st.success("✅ Ollama Connected")
    else:
        st.warning("⚠️ Ollama Unavailable")
    
    if api_status['openrouter']:
        st.success("✅ OpenRouter Connected")
    else:
        st.warning("⚠️ OpenRouter Unavailable")
    
    st.markdown("---")
    
    # Instructions
    st.markdown("### 💡 How to Use")
    st.markdown("""
    1. Select a topic and subtopics
    2. Click "Generate Quiz"
    3. Answer all 10 questions
    4. Submit to see your score!
    """)

# Main content
st.markdown('<div class="app-title">📝 AI MCQ Quiz Challenge</div>', unsafe_allow_html=True)
st.markdown('<div class="app-subtitle">Test Your Knowledge with AI-Generated Questions!</div>', unsafe_allow_html=True)

# Quiz State: Setup
if st.session_state.quiz_state == 'setup':
    if not st.session_state.selected_topic or not st.session_state.selected_subtopics:
        st.info("👈 Please select a topic and subtopics from the sidebar to get started!")
    else:
        st.markdown(f"### 🎯 Ready to Quiz: {st.session_state.selected_topic}")
        st.markdown(f"**Subtopics:** {', '.join(st.session_state.selected_subtopics)}")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Generate 10-Question Quiz", type="primary"):
                with st.spinner("🤔 Generating 10 MCQ questions... This may take a minute..."):
                    questions = []
                    progress_bar = st.progress(0)
                    
                    for i in range(10):
                        question = st.session_state.question_generator.generate_mcq_question(
                            main_topic=st.session_state.selected_topic,
                            subtopics=st.session_state.selected_subtopics
                        )
                        if question:
                            questions.append(question)
                        progress_bar.progress((i + 1) / 10)
                    
                    if len(questions) == 10:
                        st.session_state.questions = questions
                        st.session_state.quiz_state = 'taking_quiz'
                        st.session_state.user_answers = {}
                        st.experimental_rerun()
                    else:
                        st.error(f"❌ Only generated {len(questions)} questions. Please check API configuration and try again.")

# Quiz State: Taking Quiz
elif st.session_state.quiz_state == 'taking_quiz':
    st.markdown(f'<div class="progress-text">📊 Quiz Progress: Answer all 10 questions below</div>', unsafe_allow_html=True)
    
    # Display all questions
    for idx, question in enumerate(st.session_state.questions, 1):
        st.markdown(f"""
        <div class="question-card">
            <span class="question-number">Question {idx}</span>
            <div class="question-text">{question['question']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Radio buttons for MCQ options
        options = question.get('options', ['A', 'B', 'C', 'D'])
        
        answer = st.radio(
            f"Select your answer for Question {idx}:",
            options=options,
            key=f"q_{idx}",
            label_visibility="collapsed"
        )
        
        st.session_state.user_answers[idx] = answer
        st.markdown("---")
    
    # Submit button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("✅ Submit Quiz", type="primary"):
            if len(st.session_state.user_answers) == 10:
                st.session_state.quiz_state = 'results'
                st.experimental_rerun()
            else:
                st.warning("⚠️ Please answer all questions before submitting!")

# Quiz State: Results
elif st.session_state.quiz_state == 'results':
    # Calculate score
    correct_count = 0
    
    st.markdown(f'<div class="score-display">🎉 Quiz Results 🎉</div>', unsafe_allow_html=True)
    
    # Show each question with results
    for idx, question in enumerate(st.session_state.questions, 1):
        user_answer = st.session_state.user_answers.get(idx, "No answer")
        correct_answer = question.get('correct_answer', 'N/A')
        
        # Check if correct
        is_correct = str(user_answer).strip() == str(correct_answer).strip()
        if is_correct:
            correct_count += 1
        
        st.markdown(f"""
        <div class="question-card">
            <span class="question-number">Question {idx}</span>
            <div class="question-text">{question['question']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Show all options with highlighting
        for option in question.get('options', []):
            if option == correct_answer:
                st.markdown(f'<div class="correct-answer">✅ {option} (Correct Answer)</div>', unsafe_allow_html=True)
            elif option == user_answer and not is_correct:
                st.markdown(f'<div class="wrong-answer">❌ {option} (Your Answer)</div>', unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='padding: 0.5rem; margin: 0.5rem 0;'>{option}</div>", unsafe_allow_html=True)
        
        st.markdown("---")
    
    # Final score
    score_percentage = (correct_count / 10) * 100
    st.markdown(f"""
    <div class="score-display">
        🏆 Your Score: {correct_count}/10 ({score_percentage:.0f}%)
    </div>
    """, unsafe_allow_html=True)
    
    # Restart button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Take Another Quiz", type="primary"):
            st.session_state.quiz_state = 'setup'
            st.session_state.questions = []
            st.session_state.user_answers = {}
            st.experimental_rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: white; padding: 1rem;">
    <p style="font-size: 1.1rem; text-shadow: 1px 1px 2px rgba(0,0,0,0.2);">
        Built with ❤️ using Streamlit | Powered by AI
    </p>
</div>
""", unsafe_allow_html=True)
