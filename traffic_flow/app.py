import streamlit as st
import streamlit.components.v1 as components

# Set page configuration
st.set_page_config(page_title="Traffic Flow ML Pipeline", layout="wide")

# Read your existing HTML file
import os

current_dir = os.path.dirname(__file__)
html_path = os.path.join(current_dir, "index.html")

with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# Display the HTML in Streamlit
# Note: We use a high 'height' to ensure the dashboard isn't cut off
components.html(html_content, height=1200, scrolling=True)