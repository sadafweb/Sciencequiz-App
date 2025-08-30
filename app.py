import streamlit as st
import random
import time
from datetime import datetime

# Configure page
st.set_page_config(
    page_title="🧬 Science Quiz Master",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for attractive UI
st.markdown("""
<style>
    /* Main background gradient */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #2C3E50 0%, #3498DB 100%);
    }
    
    /* Custom card styling */
    .quiz-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    }
    
    /* Answer button styling */
    .stButton > button {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        border-radius: 10px;
        border: none;
        padding: 10px 20px;
        font-weight: bold;
        transition: all 0.3s ease;
        width: 100%;
        margin: 5px 0;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    }
    
    /* Score display */
    .score-display {
        background: linear-gradient(45deg, #FFD700, #FF8C00);
        color: #333;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        font-size: 20px;
        font-weight: bold;
        margin: 20px 0;
    }
    
    /* Progress bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        padding: 20px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        margin-bottom: 30px;
        backdrop-filter: blur(10px);
    }
    
    /* Subject selector */
    .subject-card {
        background: rgba(255, 255, 255, 0.15);
        border-radius: 10px;
        padding: 15px;
        margin: 10px;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
        border: 2px solid transparent;
    }
    
    .subject-card:hover {
        border: 2px solid #4ECDC4;
        transform: scale(1.05);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'quiz_started' not in st.session_state:
    st.session_state.quiz_started = False
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'questions' not in st.session_state:
    st.session_state.questions = []
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = []
if 'selected_subject' not in st.session_state:
    st.session_state.selected_subject = None
if 'quiz_completed' not in st.session_state:
    st.session_state.quiz_completed = False

# Science questions database
SCIENCE_QUESTIONS = {
    "Physics": [
        {
            "question": "What is the speed of light in vacuum?",
            "options": ["299,792,458 m/s", "300,000,000 m/s", "150,000,000 m/s", "199,792,458 m/s"],
            "correct": 0,
            "explanation": "The speed of light in vacuum is exactly 299,792,458 meters per second."
        },
        {
            "question": "Who formulated the theory of relativity?",
            "options": ["Isaac Newton", "Albert Einstein", "Niels Bohr", "Max Planck"],
            "correct": 1,
            "explanation": "Albert Einstein formulated both special and general theories of relativity."
        },
        {
            "question": "What is the unit of electric current?",
            "options": ["Volt", "Watt", "Ampere", "Ohm"],
            "correct": 2,
            "explanation": "The ampere (A) is the SI unit of electric current."
        },
        {
            "question": "What law states that energy cannot be created or destroyed?",
            "options": ["Newton's First Law", "Law of Conservation of Energy", "Ohm's Law", "Boyle's Law"],
            "correct": 1,
            "explanation": "The Law of Conservation of Energy states that energy can neither be created nor destroyed, only transformed."
        },
        {
            "question": "What is the acceleration due to gravity on Earth?",
            "options": ["9.8 m/s²", "10.8 m/s²", "8.8 m/s²", "11.8 m/s²"],
            "correct": 0,
            "explanation": "The standard acceleration due to gravity on Earth is approximately 9.8 m/s²."
        }
    ],
    "Chemistry": [
        {
            "question": "What is the chemical symbol for gold?",
            "options": ["Go", "Gd", "Au", "Ag"],
            "correct": 2,
            "explanation": "Au comes from the Latin word 'aurum' meaning gold."
        },
        {
            "question": "What is the most abundant gas in Earth's atmosphere?",
            "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"],
            "correct": 2,
            "explanation": "Nitrogen makes up about 78% of Earth's atmosphere."
        },
        {
            "question": "What is the pH of pure water?",
            "options": ["6", "7", "8", "9"],
            "correct": 1,
            "explanation": "Pure water has a neutral pH of 7 at 25°C."
        },
        {
            "question": "Which element has the atomic number 1?",
            "options": ["Helium", "Hydrogen", "Lithium", "Carbon"],
            "correct": 1,
            "explanation": "Hydrogen is the first element on the periodic table with atomic number 1."
        },
        {
            "question": "What type of bond involves sharing electrons?",
            "options": ["Ionic", "Metallic", "Covalent", "Hydrogen"],
            "correct": 2,
            "explanation": "Covalent bonds form when atoms share electrons to achieve stability."
        }
    ],
    "Biology": [
        {
            "question": "What is the powerhouse of the cell?",
            "options": ["Nucleus", "Ribosome", "Mitochondria", "Endoplasmic Reticulum"],
            "correct": 2,
            "explanation": "Mitochondria are called the powerhouse because they produce ATP energy."
        },
        {
            "question": "How many chambers does a human heart have?",
            "options": ["2", "3", "4", "5"],
            "correct": 2,
            "explanation": "The human heart has four chambers: two atria and two ventricles."
        },
        {
            "question": "What is the basic unit of heredity?",
            "options": ["DNA", "RNA", "Gene", "Chromosome"],
            "correct": 2,
            "explanation": "A gene is the basic unit of heredity and contains instructions for traits."
        },
        {
            "question": "Which blood type is the universal donor?",
            "options": ["A", "B", "AB", "O"],
            "correct": 3,
            "explanation": "Type O blood is the universal donor because it has no antigens."
        },
        {
            "question": "What process do plants use to make food?",
            "options": ["Respiration", "Photosynthesis", "Transpiration", "Fermentation"],
            "correct": 1,
            "explanation": "Photosynthesis converts sunlight, water, and CO2 into glucose and oxygen."
        }
    ],
    "Earth Science": [
        {
            "question": "What is the outermost layer of Earth called?",
            "options": ["Mantle", "Core", "Crust", "Lithosphere"],
            "correct": 2,
            "explanation": "The crust is the thin, outermost layer of Earth where we live."
        },
        {
            "question": "What causes tides on Earth?",
            "options": ["Sun's gravity", "Moon's gravity", "Earth's rotation", "Wind patterns"],
            "correct": 1,
            "explanation": "The Moon's gravitational pull is the primary cause of ocean tides."
        },
        {
            "question": "What type of rock is formed from cooled magma?",
            "options": ["Sedimentary", "Metamorphic", "Igneous", "Limestone"],
            "correct": 2,
            "explanation": "Igneous rocks form when magma or lava cools and solidifies."
        },
        {
            "question": "What is the study of weather called?",
            "options": ["Geology", "Meteorology", "Astronomy", "Oceanography"],
            "correct": 1,
            "explanation": "Meteorology is the scientific study of weather and atmospheric conditions."
        },
        {
            "question": "Which layer of the atmosphere contains the ozone layer?",
            "options": ["Troposphere", "Stratosphere", "Mesosphere", "Thermosphere"],
            "correct": 1,
            "explanation": "The ozone layer is located in the stratosphere, about 10-30 km above Earth."
        }
    ],
    "Astronomy": [
        {
            "question": "What is the closest star to Earth?",
            "options": ["Alpha Centauri", "Sirius", "The Sun", "Proxima Centauri"],
            "correct": 2,
            "explanation": "The Sun is our closest star, about 93 million miles away."
        },
        {
            "question": "How many planets are in our solar system?",
            "options": ["7", "8", "9", "10"],
            "correct": 1,
            "explanation": "There are 8 planets since Pluto was reclassified as a dwarf planet in 2006."
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["Saturn", "Jupiter", "Neptune", "Earth"],
            "correct": 1,
            "explanation": "Jupiter is the largest planet, with a mass greater than all other planets combined."
        },
        {
            "question": "What galaxy do we live in?",
            "options": ["Andromeda", "Milky Way", "Whirlpool", "Magellanic"],
            "correct": 1,
            "explanation": "We live in the Milky Way galaxy, which contains billions of stars."
        },
        {
            "question": "What is a light-year?",
            "options": ["Time measurement", "Distance measurement", "Speed measurement", "Temperature measurement"],
            "correct": 1,
            "explanation": "A light-year is the distance light travels in one year, about 6 trillion miles."
        }
    ]
}

def get_random_questions(subject, num_questions=5):
    """Get random questions from selected subject"""
    questions = SCIENCE_QUESTIONS[subject].copy()
    random.shuffle(questions)
    return questions[:num_questions]

def reset_quiz():
    """Reset quiz state"""
    st.session_state.quiz_started = False
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.questions = []
    st.session_state.user_answers = []
    st.session_state.selected_subject = None
    st.session_state.quiz_completed = False

# Header
st.markdown("""
<div class="main-header">
    <h1>🧬 Science Quiz Master 🚀</h1>
    <p style="font-size: 18px; margin: 10px 0;">Test your knowledge across all science topics!</p>
</div>
""", unsafe_allow_html=True)

# Sidebar for navigation and stats
with st.sidebar:
    st.markdown("### 📊 Quiz Dashboard")
    
    if st.session_state.quiz_started and not st.session_state.quiz_completed:
        st.markdown(f"**Subject:** {st.session_state.selected_subject}")
        st.markdown(f"**Question:** {st.session_state.current_question + 1}/5")
        st.markdown(f"**Current Score:** {st.session_state.score}")
        
        # Progress bar
        progress = (st.session_state.current_question) / 5
        st.progress(progress)
    
    st.markdown("---")
    st.markdown("### 🎯 Instructions")
    st.markdown("""
    1. Choose a science subject
    2. Answer 5 random questions
    3. Get instant feedback
    4. See your final score!
    """)
    
    if st.button("🔄 Reset Quiz", type="secondary"):
        reset_quiz()
        st.rerun()

# Main content area
if not st.session_state.quiz_started:
    # Subject selection screen
    st.markdown("## 🔬 Choose Your Science Subject")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("⚛️ Physics", key="physics", help="Test your physics knowledge!"):
            st.session_state.selected_subject = "Physics"
            st.session_state.questions = get_random_questions("Physics")
            st.session_state.quiz_started = True
            st.rerun()
        
        if st.button("🧪 Chemistry", key="chemistry", help="Explore chemical reactions!"):
            st.session_state.selected_subject = "Chemistry"
            st.session_state.questions = get_random_questions("Chemistry")
            st.session_state.quiz_started = True
            st.rerun()
    
    with col2:
        if st.button("🧬 Biology", key="biology", help="Discover life sciences!"):
            st.session_state.selected_subject = "Biology"
            st.session_state.questions = get_random_questions("Biology")
            st.session_state.quiz_started = True
            st.rerun()
        
        if st.button("🌍 Earth Science", key="earth", help="Learn about our planet!"):
            st.session_state.selected_subject = "Earth Science"
            st.session_state.questions = get_random_questions("Earth Science")
            st.session_state.quiz_started = True
            st.rerun()
    
    with col3:
        if st.button("🌟 Astronomy", key="astronomy", help="Explore the cosmos!"):
            st.session_state.selected_subject = "Astronomy"
            st.session_state.questions = get_random_questions("Astronomy")
            st.session_state.quiz_started = True
            st.rerun()
    
    # Fun facts section
    st.markdown("---")
    st.markdown("## 🎉 Fun Science Facts")
    
    facts = [
        "🔬 A teaspoon of neutron star material would weigh about 6 billion tons!",
        "⚡ Lightning is 5 times hotter than the surface of the Sun!",
        "🧬 Humans share 60% of their DNA with bananas!",
        "🌊 There's more water in the atmosphere than in all the rivers combined!",
        "⭐ There are more possible games of chess than atoms in the observable universe!"
    ]
    
    for fact in facts:
        st.markdown(f"- {fact}")

elif st.session_state.quiz_started and not st.session_state.quiz_completed:
    # Quiz in progress
    current_q = st.session_state.current_question
    question_data = st.session_state.questions[current_q]
    
    # Question display
    st.markdown(f"""
    <div class="quiz-card">
        <h2>Question {current_q + 1} of 5</h2>
        <h3>{question_data['question']}</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Answer options
    st.markdown("### Choose your answer:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button(f"A) {question_data['options'][0]}", key="opt_0"):
            st.session_state.user_answers.append(0)
            if 0 == question_data['correct']:
                st.session_state.score += 1
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Wrong! Correct answer: {question_data['options'][question_data['correct']]}")
            
            st.info(f"💡 {question_data['explanation']}")
            time.sleep(2)
            
            if current_q < 4:
                st.session_state.current_question += 1
                st.rerun()
            else:
                st.session_state.quiz_completed = True
                st.rerun()
        
        if st.button(f"C) {question_data['options'][2]}", key="opt_2"):
            st.session_state.user_answers.append(2)
            if 2 == question_data['correct']:
                st.session_state.score += 1
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Wrong! Correct answer: {question_data['options'][question_data['correct']]}")
            
            st.info(f"💡 {question_data['explanation']}")
            time.sleep(2)
            
            if current_q < 4:
                st.session_state.current_question += 1
                st.rerun()
            else:
                st.session_state.quiz_completed = True
                st.rerun()
    
    with col2:
        if st.button(f"B) {question_data['options'][1]}", key="opt_1"):
            st.session_state.user_answers.append(1)
            if 1 == question_data['correct']:
                st.session_state.score += 1
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Wrong! Correct answer: {question_data['options'][question_data['correct']]}")
            
            st.info(f"💡 {question_data['explanation']}")
            time.sleep(2)
            
            if current_q < 4:
                st.session_state.current_question += 1
                st.rerun()
            else:
                st.session_state.quiz_completed = True
                st.rerun()
        
        if st.button(f"D) {question_data['options'][3]}", key="opt_3"):
            st.session_state.user_answers.append(3)
            if 3 == question_data['correct']:
                st.session_state.score += 1
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Wrong! Correct answer: {question_data['options'][question_data['correct']]}")
            
            st.info(f"💡 {question_data['explanation']}")
            time.sleep(2)
            
            if current_q < 4:
                st.session_state.current_question += 1
                st.rerun()
            else:
                st.session_state.quiz_completed = True
                st.rerun()

else:
    # Quiz completed - results screen
    st.markdown("## 🎊 Quiz Complete!")
    
    score_percentage = (st.session_state.score / 5) * 100
    
    # Score display with celebration
    if score_percentage >= 80:
        emoji = "🏆"
        message = "Outstanding! You're a science superstar!"
        color = "#FFD700"
    elif score_percentage >= 60:
        emoji = "🎉"
        message = "Great job! You know your science!"
        color = "#4ECDC4"
    else:
        emoji = "📚"
        message = "Keep studying! Science is fascinating!"
        color = "#FF6B6B"
    
    st.markdown(f"""
    <div style="background: {color}; color: #333; padding: 30px; border-radius: 15px; text-align: center; margin: 20px 0;">
        <h1>{emoji} Final Score: {st.session_state.score}/5 ({score_percentage:.0f}%)</h1>
        <h3>{message}</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Detailed results
    st.markdown("### 📋 Detailed Results")
    
    for i, question in enumerate(st.session_state.questions):
        user_answer = st.session_state.user_answers[i] if i < len(st.session_state.user_answers) else None
        is_correct = user_answer == question['correct']
        
        status = "✅" if is_correct else "❌"
        st.markdown(f"""
        **{status} Question {i+1}:** {question['question']}  
        **Your answer:** {question['options'][user_answer] if user_answer is not None else 'No answer'}  
        **Correct answer:** {question['options'][question['correct']]}
        """)
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Try Same Subject", type="primary"):
            st.session_state.questions = get_random_questions(st.session_state.selected_subject)
            st.session_state.current_question = 0
            st.session_state.score = 0
            st.session_state.user_answers = []
            st.session_state.quiz_completed = False
            st.rerun()
    
    with col2:
        if st.button("📚 New Subject", type="secondary"):
            reset_quiz()
            st.rerun()
    
    with col3:
        if st.button("📤 Share Results", type="secondary"):
            st.balloons()
            st.success(f"🎯 I scored {st.session_state.score}/5 ({score_percentage:.0f}%) in {st.session_state.selected_subject} on Science Quiz Master!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px; color: rgba(255,255,255,0.7);">
    <p>🧬 Science Quiz Master | Built with Streamlit | Keep Learning! 🚀</p>
</div>
""", unsafe_allow_html=True)