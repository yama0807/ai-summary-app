import streamlit as st

st.title("文章要約Webアプリ")

text = st.text_area("要約したい文章を入力してください", height=200)

if st.button("要約する") and text:
    st.subheader("結果")
    st.write("ここに結果が表示されます")