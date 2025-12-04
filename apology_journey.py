import streamlit as st
import time

st.set_page_config(
    page_title="A Little Journey For You 🐕",
    page_icon="🌸",
    layout="centered"
)

# Custom CSS with dachshund theme and cloudy animations
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@400;700&family=Quicksand:wght@300;400;500;600&display=swap');

.stApp {
    background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 50%, #ffeaa7 100%);
    background-size: 400% 400%;
    animation: gradientShift 15s ease infinite;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Floating clouds */
.cloud-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    overflow: hidden;
    z-index: 0;
}

.cloud {
    position: absolute;
    background: rgba(255, 255, 255, 0.7);
    border-radius: 50%;
    filter: blur(20px);
    animation: floatCloud 20s ease-in-out infinite;
}

.cloud1 { width: 200px; height: 80px; top: 10%; left: -10%; animation-delay: 0s; }
.cloud2 { width: 150px; height: 60px; top: 30%; left: -15%; animation-delay: 5s; }
.cloud3 { width: 180px; height: 70px; top: 60%; left: -12%; animation-delay: 10s; }

@keyframes floatCloud {
    0% { transform: translateX(0); opacity: 0.6; }
    50% { opacity: 0.9; }
    100% { transform: translateX(calc(100vw + 200px)); opacity: 0.6; }
}

/* Main content styling */
.main-title {
    font-family: 'Caveat', cursive;
    font-size: 4rem;
    color: #8B4513;
    text-align: center;
    text-shadow: 2px 2px 4px rgba(139, 69, 19, 0.2);
    animation: fadeInDown 1.5s ease-out;
    margin-bottom: 0;
}

.dachshund-row {
    font-size: 3rem;
    text-align: center;
    animation: waddle 2s ease-in-out infinite;
    margin: 20px 0;
}

@keyframes waddle {
    0%, 100% { transform: translateX(0) rotate(0deg); }
    25% { transform: translateX(-10px) rotate(-3deg); }
    75% { transform: translateX(10px) rotate(3deg); }
}

@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-30px); }
    to { opacity: 1; transform: translateY(0); }
}

.sorry-text {
    font-family: 'Quicksand', sans-serif;
    font-size: 1.5rem;
    color: #5D4037;
    text-align: center;
    background: rgba(255, 255, 255, 0.6);
    padding: 30px;
    border-radius: 30px;
    margin: 30px auto;
    max-width: 600px;
    animation: fadeIn 2s ease-out 0.5s both;
    box-shadow: 0 10px 40px rgba(139, 69, 19, 0.15);
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

.reveal-card {
    font-family: 'Quicksand', sans-serif;
    background: linear-gradient(145deg, #fff9f0 0%, #ffe4c9 100%);
    border-radius: 25px;
    padding: 40px;
    margin: 25px auto;
    max-width: 500px;
    box-shadow: 0 15px 50px rgba(139, 69, 19, 0.2);
    border: 3px solid #DEB887;
    text-align: center;
    animation: popIn 0.8s cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

@keyframes popIn {
    from { opacity: 0; transform: scale(0.8); }
    to { opacity: 1; transform: scale(1); }
}

.reveal-card h2 {
    font-family: 'Caveat', cursive;
    color: #8B4513;
    font-size: 2.5rem;
    margin-bottom: 15px;
}

.reveal-card p {
    color: #5D4037;
    font-size: 1.3rem;
    line-height: 1.8;
}

.reveal-card .time {
    font-weight: 600;
    color: #D2691E;
    font-size: 1.5rem;
}

.heart-footer {
    text-align: center;
    font-size: 2rem;
    animation: heartbeat 1.5s ease-in-out infinite;
    margin-top: 40px;
}

@keyframes heartbeat {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.1); }
}

.stButton > button {
    font-family: 'Quicksand', sans-serif !important;
    background: linear-gradient(145deg, #DEB887, #D2691E) !important;
    color: white !important;
    border: none !important;
    padding: 15px 50px !important;
    font-size: 1.3rem !important;
    border-radius: 50px !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 8px 25px rgba(210, 105, 30, 0.3) !important;
}

.stButton > button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 12px 35px rgba(210, 105, 30, 0.4) !important;
}

.stButton {
    display: flex;
    justify-content: center;
}

/* Chico the fluffy black dog with grey beard */
.chico {
    display: inline-block;
    position: relative;
    width: 60px;
    height: 60px;
    margin: 0 10px;
    animation: chicoWiggle 2s ease-in-out infinite;
}

.chico-body {
    position: absolute;
    width: 50px;
    height: 45px;
    background: radial-gradient(ellipse at center, #2a2a2a 0%, #1a1a1a 70%, #0d0d0d 100%);
    border-radius: 50%;
    top: 15px;
    left: 5px;
    box-shadow:
        inset -3px -3px 8px rgba(60,60,60,0.4),
        inset 3px 3px 8px rgba(0,0,0,0.6);
}

.chico-body::before {
    content: '';
    position: absolute;
    width: 100%;
    height: 100%;
    background: radial-gradient(ellipse at 30% 30%, rgba(80,80,80,0.3) 0%, transparent 50%);
    border-radius: 50%;
}

.chico-head {
    position: absolute;
    width: 40px;
    height: 38px;
    background: radial-gradient(ellipse at center, #2a2a2a 0%, #1a1a1a 60%, #0d0d0d 100%);
    border-radius: 50%;
    top: 0;
    left: 10px;
    z-index: 2;
    box-shadow: inset -2px -2px 6px rgba(60,60,60,0.3);
}

.chico-beard {
    position: absolute;
    width: 28px;
    height: 20px;
    background: linear-gradient(180deg, #6b6b6b 0%, #9a9a9a 50%, #b8b8b8 100%);
    border-radius: 0 0 50% 50%;
    top: 20px;
    left: 16px;
    z-index: 3;
}

.chico-ear-left, .chico-ear-right {
    position: absolute;
    width: 18px;
    height: 25px;
    background: radial-gradient(ellipse at center, #252525 0%, #1a1a1a 100%);
    border-radius: 50% 50% 40% 40%;
    top: -2px;
    z-index: 1;
}

.chico-ear-left { left: 2px; transform: rotate(-15deg); }
.chico-ear-right { right: 2px; transform: rotate(15deg); }

.chico-eye-left, .chico-eye-right {
    position: absolute;
    width: 8px;
    height: 8px;
    background: radial-gradient(circle at 30% 30%, #4a3728 0%, #2a1a0a 100%);
    border-radius: 50%;
    top: 12px;
    z-index: 4;
    box-shadow: inset 1px 1px 2px rgba(255,255,255,0.3);
}

.chico-eye-left::after, .chico-eye-right::after {
    content: '';
    position: absolute;
    width: 3px;
    height: 3px;
    background: white;
    border-radius: 50%;
    top: 1px;
    left: 1px;
}

.chico-eye-left { left: 12px; }
.chico-eye-right { right: 12px; }

.chico-nose {
    position: absolute;
    width: 10px;
    height: 7px;
    background: radial-gradient(ellipse at 40% 30%, #3a3a3a 0%, #1a1a1a 100%);
    border-radius: 50%;
    top: 18px;
    left: 15px;
    z-index: 4;
}

.chico-tail {
    position: absolute;
    width: 15px;
    height: 25px;
    background: radial-gradient(ellipse at center, #2a2a2a 0%, #1a1a1a 100%);
    border-radius: 50%;
    top: 10px;
    right: -5px;
    transform: rotate(30deg);
    animation: tailWag 0.5s ease-in-out infinite;
    transform-origin: bottom center;
}

@keyframes chicoWiggle {
    0%, 100% { transform: translateY(0) rotate(0deg); }
    25% { transform: translateY(-3px) rotate(-2deg); }
    75% { transform: translateY(-3px) rotate(2deg); }
}

@keyframes tailWag {
    0%, 100% { transform: rotate(30deg); }
    50% { transform: rotate(50deg); }
}

.chico-row {
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: 'Quicksand', sans-serif;
    font-size: 1.2rem;
    color: #5D4037;
    margin: 20px 0;
    animation: fadeIn 1s ease-out;
}
</style>

<div class="cloud-container">
    <div class="cloud cloud1"></div>
    <div class="cloud cloud2"></div>
    <div class="cloud cloud3"></div>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if 'step' not in st.session_state:
    st.session_state.step = 0

# Chico HTML component
chico_html = '''
<div class="chico">
    <div class="chico-ear-left"></div>
    <div class="chico-ear-right"></div>
    <div class="chico-head"></div>
    <div class="chico-beard"></div>
    <div class="chico-eye-left"></div>
    <div class="chico-eye-right"></div>
    <div class="chico-nose"></div>
    <div class="chico-body"></div>
    <div class="chico-tail"></div>
</div>
'''

# Main title
st.markdown('<h1 class="main-title">Hey Brösel,</h1>', unsafe_allow_html=True)
st.markdown(f'<div class="chico-row">{chico_html}<span>Chico says hi!</span>{chico_html}</div>', unsafe_allow_html=True)

# Step 0: Apology
if st.session_state.step == 0:
    st.markdown('''
    <div class="sorry-text">
        <p>I've been thinking about how I treated you, and my heart feels so heavy.
        I was mean to you, and you didn't deserve that. Not even a little bit.</p>
        <br>
        <p><strong>I am really, truly sorry, Marie.</strong></p>
        <br>
        <p>You are my favorite person in this whole world,
        and I want to make it up to you... 🐾</p>
        <p style="font-size: 0.9rem; margin-top: 15px; color: #8B4513;">— Chico agrees ❤️</p>
    </div>
    ''', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🐕 Let me show you something...", key="start"):
            st.session_state.step = 1
            st.rerun()

# Step 1: First reveal - Massage
elif st.session_state.step == 1:
    st.markdown('''
    <div class="reveal-card">
        <h2>✨ First Stop ✨</h2>
        <p style="font-size: 3rem;">💆‍♀️</p>
        <p>Tomorrow, you deserve a</p>
        <p style="font-size: 1.8rem; color: #8B4513;"><strong>Relaxing Massage</strong></p>
        <br>
        <p>📍 <strong>Mirra Porto</strong></p>
        <p class="time">🕠 17:30</p>
        <br>
        <p style="font-size: 1rem; color: #A0522D;">Time to melt all that stress away... 🐾</p>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown(f'<div class="chico-row">{chico_html}<span>Chico is excited!</span>{chico_html}</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🌸 But wait, there's more...", key="next"):
            st.session_state.step = 2
            st.rerun()

# Step 2: Second reveal - Sushi
elif st.session_state.step == 2:
    st.markdown('''
    <div class="reveal-card">
        <h2>✨ First Stop ✨</h2>
        <p>💆‍♀️ Massage at <strong>Mirra Porto</strong> • 17:30</p>
    </div>
    ''', unsafe_allow_html=True)

    time.sleep(0.5)

    st.markdown('''
    <div class="reveal-card">
        <h2>🍣 And Then... 🍣</h2>
        <p style="font-size: 3rem;">🍱🥢</p>
        <p>After you're all relaxed and glowing...</p>
        <p style="font-size: 1.8rem; color: #8B4513;"><strong>Sushi Dinner!</strong></p>
        <br>
        <p>📍 <strong>Subenshi</strong></p>
        <br>
        <p style="font-size: 1rem; color: #A0522D;">All the sushi your heart desires 🐾</p>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown(f'<div class="chico-row">{chico_html}<span>Chico wants sushi too!</span>{chico_html}</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💕 One more thing...", key="final"):
            st.session_state.step = 3
            st.rerun()

# Step 3: Final message
elif st.session_state.step == 3:
    st.markdown('''
    <div class="sorry-text" style="background: linear-gradient(145deg, rgba(255,182,193,0.7), rgba(255,228,225,0.8));">
        <p style="font-size: 2rem;">💕</p>
        <p>You mean everything to me.</p>
        <p>I promise to be better, kinder, and not so stupid.</p>
        <p>Because you deserve nothing less than the world.</p>
        <br>
        <p style="font-size: 1.8rem;"><strong>I love you so much.</strong></p>
        <p style="font-size: 1.5rem; margin-top: 20px;">Chico loves you too! ❤️</p>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('''
    <div class="reveal-card" style="background: linear-gradient(145deg, #fffaf5, #fff0e6);">
        <h2>📋 Your Special Day 📋</h2>
        <p>🕠 <strong>17:30</strong> — I'll bring you to your massage at Mirra Porto</p>
        <p>🍣 <strong>After</strong> — We go to Subenshi for sushi together</p>
        <p style="margin-top: 20px;">🐾 You deserve this 🐾</p>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown(f'<div class="chico-row">{chico_html}<span>💕 Marie 💕 Forever</span>{chico_html}</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Start from beginning", key="restart"):
            st.session_state.step = 0
            st.rerun()

