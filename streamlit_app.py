import streamlit as st
import requests
import os

st.set_page_config(page_title="PlumbID Search", page_icon="🔧", layout="wide")

st.title("🔧 PlumbID - Plumbing Parts Search")
st.markdown("Search for plumbing parts by name, brand, MPN, category, description, or compatible models")

API_BASE = st.secrets.get("API_BASE", "https://dbf78f2f-5a2f-4729-b3a0-8d48b5d373de-00-dx5arw7q41z4.picard.replit.dev")

query = st.text_input("🔍 Search for parts:", placeholder="e.g., valve, Vaillant, 178978")

if query:
    with st.spinner(f"Searching for '{query}'..."):
        try:
            response = requests.get(f"{API_BASE}/search", params={"q": query}, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                results = data.get('results', data) if isinstance(data, dict) else data
                
                if len(results) > 0:
                    st.success(f"Found {len(results)} result(s)")
                    
                    for idx, part in enumerate(results, 1):
                        with st.expander(f"**{idx}. {part.get('part_name', 'N/A')}** - {part.get('brand', 'N/A')}"):
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                st.markdown(f"**Part ID:** {part.get('part_id', 'N/A')}")
                                st.markdown(f"**MPN:** {part.get('mpn', 'N/A')}")
                                st.markdown(f"**Alt MPN:** {part.get('alt_mpn', 'N/A')}")
                                st.markdown(f"**Brand:** {part.get('brand', 'N/A')}")
                                st.markdown(f"**Category:** {part.get('category', 'N/A')}")
                            
                            with col2:
                                st.markdown(f"**Description:** {part.get('description', 'N/A')}")
                                st.markdown(f"**Compatible Models:** {part.get('compatible_models', 'N/A')}")
                                
                                if part.get('datasheet_url'):
                                    st.markdown(f"[📄 View Datasheet]({part.get('datasheet_url')})")
                                if part.get('image_url'):
                                    st.markdown(f"[🖼️ View Image]({part.get('image_url')})")
                else:
                    st.warning(f"No results found for '{query}'")
            else:
                st.error(f"Error: API returned status code {response.status_code}")
                st.code(response.text)
        
        except requests.exceptions.RequestException as e:
            st.error(f"❌ Connection Error: Could not connect to API at {API_BASE}")
            st.code(str(e))
            st.info("Make sure your Replit backend API is running!")

with st.sidebar:
    st.subheader("API Information")
    st.code(f"API URL: {API_BASE}")
    
    if st.button("Check API Health"):
        try:
            response = requests.get(f"{API_BASE}/health", timeout=5)
            if response.status_code == 200 and response.json().get("status") == "ok":
                st.success("✅ API is healthy!")
            else:
                st.error("❌ API health check failed")
        except Exception as e:
            st.error(f"❌ Cannot reach API: {str(e)}")
    
    st.markdown("---")
    st.markdown("**Available Endpoints:**")
    st.code("GET /health")
    st.code("GET /search?q=<query>")
    
    st.markdown("---")
    st.markdown("### How to Configure")
    st.markdown("""
    To use your own Replit API:
    1. Go to Streamlit Cloud settings
    2. Add a secret: `API_BASE`
    3. Set it to your Replit URL
    """)
