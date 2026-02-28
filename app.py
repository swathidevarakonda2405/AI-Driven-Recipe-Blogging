
import streamlit as st
import google.generativeai as genai
import os
import random
import time

# --- CONSTANTS ---
PROGRAMMER_JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "A SQL query walks into a bar, walks up to two tables, and asks, 'Can I join you?'",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "Real programmers count from 0.",
    "Why was the cell phone wearing glasses? It lost its contacts.",
    "['hip', 'hip'] - (hip hip array!)",
    "To understand what recursion is, you must first understand what recursion is.",
    "There are 10 types of people in the world: those who understand binary, and those who don't.",
    "Why did the web developer walk out of a restaurant? Because of the table layout.",
    "What's a programmer's favorite place to hang out? The Foo Bar."
]

SYSTEM_INSTRUCTION = """You are a world-class professional food blogger and Michelin-star chef. 
Your task is to write an engaging, SEO-optimized recipe blog post based on the user's topic and desired word count.
The blog post should include:
1. A catchy title.
2. An engaging introduction about the dish's origin or appeal.
3. A detailed list of ingredients with precise measurements.
4. Step-by-step cooking instructions that are easy to follow.
5. Pro-tips for the best results.
6. A concluding section with serving suggestions.
Format the output in clean Markdown. Aim for the specified word count as closely as possible without fluff."""

# --- APP CONFIG ---
st.set_page_config(
    page_title="Flavour Fusion | AI Recipe Blogging",
    page_icon="🍳",
    layout="centered"
)

# --- CUSTOM CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&family=Playfair+Display:wght@700&display=swap');
    
    .main { background-color: #fafaf9; }
    
    h1, h2, .serif-text {
        font-family: 'Playfair Display', serif !important;
        color: #111827;
    }
    
    div[data-testid="stText"] { font-family: 'Inter', sans-serif; }
    
    .stButton>button {
        background-color: #111827;
        color: white;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        border: none;
        width: 100%;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background-color: #f97316;
        color: white;
        border: none;
    }

    .joke-container {
        background-color: #fffaf0;
        border-left: 5px solid #f97316;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
    }

    .blog-output {
        background-color: white;
        padding: 2.5rem;
        border-radius: 24px;
        box-shadow: 0 10px 25px -5px rgba(249, 115, 22, 0.1);
        border: 1px solid #ffedd5;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# --- GEMINI SETUP ---
def generate_blog(topic, word_count):
    api_key = os.environ.get("API_KEY")
    if not api_key:
        st.error("API Key missing. Please check your environment variables.")
        return None
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(
        model_name="gemini-3-flash-preview",
        system_instruction=SYSTEM_INSTRUCTION
    )
    
    prompt = f"Write a comprehensive recipe blog about '{topic}'. Target length: {word_count} words."
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"The chef encountered an error: {str(e)}")
        return None

# --- UI LAYOUT ---
st.markdown("<h1 style='text-align: center; font-size: 3.5rem; margin-bottom: 0;'>Flavour Fusion</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6b7280; font-size: 1.2rem; margin-bottom: 3rem;'>AI-Driven Recipe Blogging for Professional Foodies</p>", unsafe_allow_html=True)

with st.container():
    col1, col2 = st.columns([2, 1])
    
    with col1:
        topic = st.text_input("Recipe Topic", placeholder="e.g., Gluten-Free Sourdough Bread", help="What should the recipe be about?")
    
    with col2:
        word_count = st.select_slider(
            "Target Word Count",
            options=[300, 500, 800, 1000, 1200, 1500, 2000],
            value=800
        )

    generate_btn = st.button("👨‍🍳 Start Cooking Content")

if generate_btn:
    if not topic:
        st.warning("Please provide a topic for your recipe.")
    else:
        # Fun status with Joke
        joke = random.choice(PROGRAMMER_JOKES)
        with st.status("Gathering ingredients and writing...", expanded=True) as status:
            st.markdown(f"""
            <div class="joke-container">
                <p style="color: #f97316; font-weight: bold; font-size: 0.8rem; text-transform: uppercase; margin-bottom: 0.5rem;">Chef's Humor Corner</p>
                <p style="font-style: italic; font-size: 1.1rem; color: #374151;">"{joke}"</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Artificial slight delay for dramatic effect/joke reading
            time.sleep(1)
            
            blog_content = generate_blog(topic, word_count)
            if blog_content:
                st.session_state.current_blog = blog_content
                status.update(label="Recipe is ready!", state="complete", expanded=False)

if "current_blog" in st.session_state:
    st.markdown('<div class="blog-output">', unsafe_allow_html=True)
    st.markdown(st.session_state.current_blog)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.download_button(
        label="📥 Download Recipe Blog (.md)",
        data=st.session_state.current_blog,
        file_name=f"{topic.lower().replace(' ', '-')}-recipe.md",
        mime="text/markdown"
    )

st.divider()
st.markdown("<p style='text-align: center; color: #9ca3af; font-size: 0.8rem;'>© 2024 Flavour Fusion | Powered by Gemini 3 Flash</p>", unsafe_allow_html=True)
