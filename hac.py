import streamlit as st
from PIL import Image

# 폴더 내의 이미지 출력
img = Image.open('image/book.png')
st.image(img)