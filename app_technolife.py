import os
import requests
import streamlit as st
from bs4 import BeautifulSoup

st.title("Technolife Gold Jewelry Scraper")

url = 'https://www.technolife.com/category/gold-silver-jewel/gold-jewel'

headers = {
    'User-Agent': 'Mozilla/5.0'
}

@st.cache_data
def fetch_page(url):
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    return response.text

try:
    html = fetch_page(url)
    soup = BeautifulSoup(html, 'html.parser')

    descriptions = soup.select('section.relative.w-full h2')
    prices = soup.select('section.relative.w-full p.text-primary-shade-1')
    images = soup.select('section.relative.w-full img')

    st.subheader("Descriptions")
    for item in descriptions:
        text = item.get_text(strip=True)
        if text:
            st.write(text)

    st.subheader("Prices")
    for item in prices:
        text = item.get_text(strip=True)
        if text:
            st.write(text)

    st.subheader("Images")
    os.makedirs('images', exist_ok=True)

    for i, item in enumerate(images):
        src = item.get('src') or item.get('data-src')
        if not src:
            continue

        if src.startswith('http'):
            img_url = src
        else:
            img_url = 'https://www.technolife.com' + src

        try:
            img_response = requests.get(img_url, headers=headers, timeout=15)
            img_response.raise_for_status()

            file_path = f'images/img_{i}.png'
            with open(file_path, 'wb') as file:
                file.write(img_response.content)

            st.image(img_url, caption=f"Image {i}", use_container_width=True)

        except Exception as e:
            st.warning(f"Failed to download image {i}: {e}")

except Exception as e:
    st.error(f"Error fetching page: {e}")
