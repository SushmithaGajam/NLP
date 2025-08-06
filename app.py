import streamlit as st
from feedback import analyze_text

st.title("Instant Assignment Feedback")
text = st.text_area("Paste your assignment below:")

if st.button("Analyze"):
    result = analyze_text(text)
    st.subheader("Corrected Text")
    st.write(result["corrected_text"])
    st.subheader("Feedback")
    for item in result["sentence_feedback"]:
        st.write(f"*Sentence:* {item['sentence']}")
        for issue in item["issues"]:
            st.write(f"- {issue}")