import streamlit as st
import math
# streamlit run C:\Users\Ravin\AppData\Roaming\JetBrains\PyCharm2025.2\scratches\calculator.py
# Page config
st.set_page_config(page_title="Scientific Calculator", page_icon="🔢", layout="centered")

# Custom CSS for beautiful buttons
st.markdown("""
    <style>
    .stButton > button {
        width: 100%;
        height: 60px;
        font-size: 20px;
        font-weight: bold;
        border-radius: 10px;
        border: none;
        transition: all 0.3s;
    }
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    div[data-testid="column"] {
        padding: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'display' not in st.session_state:
    st.session_state.display = '0'
if 'mode' not in st.session_state:
    st.session_state.mode = 'Scientific'

# Title
st.title("Scientific Calculator")

# Mode toggle
mode = st.radio("Mode:", ['Standard', 'Scientific'], horizontal=True, key='mode')

# Display
st.markdown(f"### Display: `{st.session_state.display}`")


def update_display(value):
    if st.session_state.display == '0' or st.session_state.display == 'Error':
        st.session_state.display = str(value)
    else:
        st.session_state.display += str(value)


def calculate():
    try:
        # Replace common math functions for eval
        expr = st.session_state.display
        expr = expr.replace('π', str(math.pi))
        expr = expr.replace('e', str(math.e))
        expr = expr.replace('×', '*')
        expr = expr.replace('÷', '/')

        result = eval(expr)
        st.session_state.display = str(result)
    except:
        st.session_state.display = 'Error'


def clear():
    st.session_state.display = '0'


def backspace():
    if len(st.session_state.display) > 1:
        st.session_state.display = st.session_state.display[:-1]
    else:
        st.session_state.display = '0'


def apply_function(func):
    try:
        val = float(st.session_state.display)
        if func == 'sin':
            result = math.sin(math.radians(val))
        elif func == 'cos':
            result = math.cos(math.radians(val))
        elif func == 'tan':
            result = math.tan(math.radians(val))
        elif func == 'log':
            result = math.log10(val)
        elif func == 'ln':
            result = math.log(val)
        elif func == 'sqrt':
            result = math.sqrt(val)
        elif func == 'square':
            result = val ** 2
        elif func == 'cube':
            result = val ** 3
        elif func == 'factorial':
            result = math.factorial(int(val))
        elif func == 'inv':
            result = 1 / val

        st.session_state.display = str(result)
    except:
        st.session_state.display = 'Error'


# Scientific mode buttons
if st.session_state.mode == 'Scientific':
    st.markdown("#### Scientific Functions")
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        if st.button('sin', use_container_width=True):
            apply_function('sin')
    with col2:
        if st.button('cos', use_container_width=True):
            apply_function('cos')
    with col3:
        if st.button('tan', use_container_width=True):
            apply_function('tan')
    with col4:
        if st.button('log', use_container_width=True):
            apply_function('log')
    with col5:
        if st.button('ln', use_container_width=True):
            apply_function('ln')

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        if st.button('√', use_container_width=True):
            apply_function('sqrt')
    with col2:
        if st.button('x²', use_container_width=True):
            apply_function('square')
    with col3:
        if st.button('x³', use_container_width=True):
            apply_function('cube')
    with col4:
        if st.button('x!', use_container_width=True):
            apply_function('factorial')
    with col5:
        if st.button('1/x', use_container_width=True):
            apply_function('inv')

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button('π', use_container_width=True):
            update_display('π')
    with col2:
        if st.button('e', use_container_width=True):
            update_display('e')
    with col3:
        if st.button('(', use_container_width=True):
            update_display('(')
    with col4:
        if st.button(')', use_container_width=True):
            update_display(')')

# Standard calculator buttons
st.markdown("#### Calculator")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button('C', use_container_width=True):
        clear()
with col2:
    if st.button('⌫', use_container_width=True):
        backspace()
with col3:
    if st.button('%', use_container_width=True):
        update_display('%')
with col4:
    if st.button('÷', use_container_width=True):
        update_display('/')

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button('7', use_container_width=True):
        update_display('7')
with col2:
    if st.button('8', use_container_width=True):
        update_display('8')
with col3:
    if st.button('9', use_container_width=True):
        update_display('9')
with col4:
    if st.button('×', use_container_width=True):
        update_display('*')

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button('4', use_container_width=True):
        update_display('4')
with col2:
    if st.button('5', use_container_width=True):
        update_display('5')
with col3:
    if st.button('6', use_container_width=True):
        update_display('6')
with col4:
    if st.button('-', use_container_width=True):
        update_display('-')

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button('1', use_container_width=True):
        update_display('1')
with col2:
    if st.button('2', use_container_width=True):
        update_display('2')
with col3:
    if st.button('3', use_container_width=True):
        update_display('3')
with col4:
    if st.button('+', use_container_width=True):
        update_display('+')

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button('0', use_container_width=True):
        update_display('0')
with col2:
    if st.button('.', use_container_width=True):
        update_display('.')
with col3:
    if st.button('^', use_container_width=True):
        update_display('**')
with col4:
    if st.button('=', use_container_width=True, type="primary"):
        calculate()

st.markdown("---")
st.caption("💡 Tip: Use Scientific mode for advanced functions!")