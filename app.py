import streamlit as st
import string
import random

st.set_page_config(page_title="Test app", layout="wide")

st.title("Password generator")

length = st.slider("Password length", 4, 16, 8)
usr_lower = st.checkbox("Lowercase (a-z)", False)
usr_upper = st.checkbox("Uppercase (A-Z)", False)
usr_digits = st.checkbox("Digits (0-9)", False)
usr_spec = st.checkbox("Spec symbol (!@#$%)", False)
if st.button("Generate password"):
    chars = ""
    if usr_lower:
        chars += string.ascii_lowercase
    if usr_upper:
        chars += string.ascii_uppercase
    if usr_digits:
        chars += string.digits
    if usr_spec:
        chars += string.punctuation

    if not chars:
        st.warning("Please choose at least one character type")
    else:
        password = "".join(random.choice(chars) for _ in range(length))
        st.success("Password generated")
        st.code(password)

        st.subheader("Password strength")
        score = 0
        if length >= 8:
            score += 1
        if length >= 12:
            score += 1
        if usr_upper:
            score += 1
        if usr_digits:
            score += 1
        if usr_spec:
            score += 1
        if score < 3:
            st.error("Password weak")
        elif score <= 4:
            st.warning("Password medium")
        else:
            st.success("Password strong")

st.subheader("Check password")
password = st.text_input("Write password", type="password")

import re
if password:
    has_length = len(password) >= 8
    has_upper = bool(re.search(r"[A-Z]", password))
    has_lower = bool(re.search(r"[a-z]", password))
    has_digits = bool(re.search(r"\d", password))
    has_spec = bool(re.search(r"[!@#$%^&*()=_+]", password))

    st.write("✅" if has_length else "❌", "Minimum 8 symbols")
    st.write("✅" if has_upper else "❌", "Need uppercase")
    st.write("✅" if has_lower else "❌", "Need lowercase")
    st.write("✅" if has_digits else "❌", "Need digits")
    st.write("✅" if has_spec else "❌", "Need special symbol")

    level = sum([has_length, has_upper, has_lower, has_digits, has_spec])
    st.progress(level / 5)
    if level <= 2:
        st.error("Password weak")
    elif level <= 4:
        st.warning("Password medium")
    else:
        st.success("Password strong")
else:
    st.info("Write password for check")