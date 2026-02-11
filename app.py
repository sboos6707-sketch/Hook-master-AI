import streamlit as st
from groq import Groq

st.set_page_config(page_title="Hook Master AI", page_icon="🪝")
st.title("🪝 Hook Master AI")
st.markdown("### Viral Hooks aur Scripts ka Jadugar")

client = Groq(api_key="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")

topic = st.text_input("Apna Video Topic dalo:")

if st.button("Generate Magic ✨"):
    if topic:
        with st.spinner('AI dimaag laga raha hai...'):
            prompt = f"Write 3 viral hooks and a 60-second YouTube Short script for: {topic}. Language: Hinglish."
            chat_completion = client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama3-8b-8192",
            )
            st.success("Aapka Content Taiyar Hai!")
            st.write(chat_completion.choices[0].message.content)
    else:
        st.warning("Bhai pehle topic toh likh do!")

st.sidebar.markdown("---")
st.sidebar.write("💰 **Support My Work**")
st.sidebar.markdown("[Buy Me A Coffee](https://www.buymeacoffee.com/)")
          
