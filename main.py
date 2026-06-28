import streamlit as st
import random
import string

st.set_page_config(page_title="Secure Password Generator", page_icon="🔐")

st.title("🔐 Secure Password Generator")

length = st.slider("Password Length", 6, 32, 12)

use_upper = st.checkbox("Include Uppercase Letters", value=True)
use_lower = st.checkbox("Include Lowercase Letters", value=True)
use_digits = st.checkbox("Include Numbers", value=True)
use_symbols = st.checkbox("Include Symbols", value=True)

def generate_password(length):
    chars = ""

    if use_upper:
        chars += string.ascii_uppercase

    if use_lower:
        chars += string.ascii_lowercase

    if use_digits:
        chars += string.digits

    if use_symbols:
        chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    if not chars:
        return "Select at least one option."

    return ''.join(random.choice(chars) for _ in range(length))

if st.button("Generate Password"):
    password = generate_password(length)

    st.success("Password Generated Successfully")
    st.code(password)

    strength = 0

    if length >= 8:
        strength += 1
    if length >= 12:
        strength += 1
    if use_digits:
        strength += 1
    if use_symbols:
        strength += 1

    st.progress(strength * 25)

    if strength <= 2:
        st.warning("Weak Password")
    elif strength == 3:
        st.info("Medium Strength Password")
    else:
        st.success("Strong Password")