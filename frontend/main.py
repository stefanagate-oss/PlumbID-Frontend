import streamlit as st
import requests
import os

# Get API base URL from secrets, environment, or default to localhost:8000
try:
    API_BASE = st.secrets.get("API_BASE")
except:
    API_BASE = None

if not API_BASE:
    API_BASE = os.getenv("API_BASE", "http://localhost:8000")

if API_BASE and not API_BASE.startswith("http"):
    API_BASE = f"https://{API_BASE}"

st.set_page_config(page_title="PlumbID Search", page_icon="🔧", layout="wide")

st.title("🔧 PlumbID - Plumbing Parts Search")
st.markdown("Search for plumbing parts by name, brand, MPN, category, description, or compatible models")

# Search input
query = st.text_input("🔍 Search for parts:", placeholder="e.g., valve, Vaillant, 178978")

if query:
    with st.spinner(f"Searching for '{query}'..."):
        try:
            # Make GET request to /search?q= endpoint
            response = requests.get(f"{API_BASE}/search", params={"q": query}, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                # Handle both response formats: direct list or object with 'results' key
                results = data.get('results', data) if isinstance(data, dict) else data
                
                if len(results) > 0:
                    st.success(f"Found {len(results)} result(s)")
                    
                    # Display results in a nice format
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
            st.info("Make sure your Flask backend is running!")

# Sidebar with API info
with st.sidebar:
    st.subheader("API Information")
    st.code(f"API URL: {API_BASE}")
    
    # Health check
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
