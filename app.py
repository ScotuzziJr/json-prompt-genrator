import streamlit as st
import json
import re

st.title("JSON Prompt Generator")

st.write("✍️ Enter your key–value pairs using the format:")
st.code("key: value; key: value; key: value;")

raw_input = st.text_area("Input", height=200)

if st.button("Generate JSON"):
    # regex to capture `key: value` pairs
    pattern = r"\s*([^:;]+?)\s*:\s*([^;]+)\s*;?"
    matches = re.findall(pattern, raw_input)

    data = {}
    for k, v in matches:
        data[k.strip()] = v.strip()

    st.subheader("Generated JSON")

    st.code(json.dumps(data, indent=4, ensure_ascii=False), language="json")

    if not matches:
        st.warning("⚠️ No valid key:value pairs found. Check your formatting.")
