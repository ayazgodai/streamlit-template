
import streamlit as st
import os

def add_navigation():
    """Add consistent navigation sidebar to all pages"""
    # Hide Streamlit's automatic navigation with CSS and style active links
    st.markdown("""
        <style>
        /* Hide Streamlit's automatic navigation menu */
        [data-testid="stSidebarNav"] {
            display: none !important;
        }
        /* Hide the navigation section if it exists */
        section[data-testid="stSidebarNav"] {
            display: none !important;
        }
        /* Alternative selector for navigation */
        div[data-testid="stSidebarNav"] {
            display: none !important;
        }
        nav[data-testid="stSidebarNav"] {
            display: none !important;
        }
        
        /* Style active navigation link with RED background for visibility */
        /* Target the page link container when active */
        div[data-testid="stPageLink"]:has(a[aria-current="page"]) {
            background-color: #F44336 !important;
            border-radius: 0.5rem !important;
            padding: 0.25rem !important;
        }
        
        /* Target the anchor tag directly when active */
        div[data-testid="stPageLink"] > a[aria-current="page"],
        div[data-testid="stPageLink"] a[aria-current="page"] {
            background-color: #F44336 !important;
            border-radius: 0.5rem !important;
            color: #FFFFFF !important;
            font-weight: 600 !important;
        }
        
        /* Alternative selector for active link in sidebar */
        section[data-testid="stSidebar"] a[aria-current="page"],
        section[data-testid="stSidebar"] div[data-testid="stPageLink"]:has(a[aria-current="page"]) {
            background-color: #F44336 !important;
            border-radius: 0.5rem !important;
        }
        
        /* Style the page link wrapper when active */
        .stPageLink a[aria-current="page"],
        [data-testid="stPageLink"] a[aria-current="page"] {
            background-color: #F44336 !important;
            border-radius: 0.5rem !important;
        }
        
        /* More specific selector for Streamlit's page link structure */
        section[data-testid="stSidebar"] [data-testid="stPageLink"]:has(a[aria-current="page"]) {
            background-color: #F44336 !important;
            border-radius: 0.5rem !important;
            margin: 0.25rem 0 !important;
        }
        
        /* Target the link element itself */
        a[data-baseweb="link"][aria-current="page"] {
            background-color: #F44336 !important;
            border-radius: 0.5rem !important;
            padding: 0.5rem !important;
            display: block !important;
            color: #FFFFFF !important;
        }
        
        /* Universal selector for any active link in sidebar */
        section[data-testid="stSidebar"] *[aria-current="page"] {
            background-color: #F44336 !important;
            border-radius: 0.5rem !important;
            color: #FFFFFF !important;
        }
        </style>
        <script>
        // JavaScript to ensure active link styling works
        function applyActiveLinkStyle() {
            // Find all active links in sidebar
            const sidebar = document.querySelector('section[data-testid="stSidebar"]');
            if (sidebar) {
                // Find all elements with aria-current="page"
                const activeElements = sidebar.querySelectorAll('[aria-current="page"]');
                activeElements.forEach(element => {
                    element.style.backgroundColor = '#F44336';
                    element.style.borderRadius = '0.5rem';
                    element.style.padding = '0.5rem 0.75rem';
                    element.style.display = 'block';
                    element.style.color = '#FFFFFF';
                    element.style.fontWeight = '600';
                    
                    // Also style parent container
                    const parent = element.parentElement;
                    if (parent && parent.getAttribute('data-testid') === 'stPageLink') {
                        parent.style.backgroundColor = '#F44336';
                        parent.style.borderRadius = '0.5rem';
                        parent.style.padding = '0.25rem';
                    }
                });
            }
        }
        
        // Run when DOM is ready
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', applyActiveLinkStyle);
        } else {
            applyActiveLinkStyle();
        }
        
        // Run after delays to catch dynamically loaded content
        setTimeout(applyActiveLinkStyle, 100);
        setTimeout(applyActiveLinkStyle, 500);
        setTimeout(applyActiveLinkStyle, 1000);
        
        // Also run when navigation changes (Streamlit reruns)
        const observer = new MutationObserver(applyActiveLinkStyle);
        if (document.body) {
            observer.observe(document.body, { childList: true, subtree: true });
        }
        </script>
    """, unsafe_allow_html=True)
    
    with st.sidebar:
        # Logo
        if os.path.exists("your_logo.png"):
            st.image("your_logo.png", width=150)
            st.markdown("---")  # Divider after logo
        
        # Navigation heading
        st.markdown("### Navigation")
        
        # Navigation links
        st.page_link("Home.py", label="Home", icon="🏠")
        st.page_link("pages/Data_Upload.py", label="Data Upload", icon="📂")
        st.page_link("pages/SQL_Query_Builder.py", label="SQL Query Builder", icon="⚙")
        st.page_link("pages/Analytics_Dashboard.py", label="Analytics Dashboard", icon="📊")
        st.page_link("pages/Settings.py", label="Settings", icon="⚙")

def add_footer():
    st.markdown("""
        <style>
        .footer {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            text-align: center;
            padding: 10px;
            font-size: 13px;
            color: #808080;
        }
        </style>
        <div class="footer">
            © 2025 Your Company Name — All Rights Reserved. Empowering decisions with data.
        </div>
        """, unsafe_allow_html=True)
