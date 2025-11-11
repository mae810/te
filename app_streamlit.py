import streamlit as st

st.set_page_config(page_title="Simple Streamlit App", page_icon="👋")

st.title("# Simple Streamlit App")
st.markdown("### A very simple application for Streamlit Cloud")

tab1, tab2 = st.tabs(["Greeter", "Text Reverser"])

with tab1:
    st.subheader("Greeter")
    
    name_input = st.text_input("Your Name", placeholder="Enter your name...", key="name")
    intensity = st.slider("Intensity", min_value=1, max_value=5, value=1, key="intensity")
    
    if st.button("Greet Me!", key="greet_btn"):
        if name_input:
            greeting = "Hello, " + name_input + "!" * int(intensity)
            st.success(greeting)
        else:
            st.warning("Please enter your name first!")

with tab2:
    st.subheader("Text Reverser")
    
    text_input = st.text_area("Enter Text", placeholder="Type something...", key="text")
    
    if st.button("Reverse!", key="reverse_btn"):
        if text_input:
            reversed_text = text_input[::-1]
            st.success(reversed_text)
        else:
            st.warning("Please enter some text first!")
