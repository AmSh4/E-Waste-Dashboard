import streamlit as st

def add_bg_from_html():
    st.markdown(
        """
        <style>

        /* Main app container - NEW vibrant gradient */
        [data-testid="stAppViewContainer"] {
            background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
            background-size: 400% 400%;
            animation: gradientBG 15s ease infinite;
            position: relative;
            overflow: hidden; /* Keep this to contain bubbles */
        }

        /* Gradient animation */
        @keyframes gradientBG {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        
        /* Default "tech" cursor for the main app area */
        body, [data-testid="stAppViewContainer"] {
            cursor: cell;
        }

        /* Standard pointer for all interactive elements */
        button, a, input, [data-testid="stSelectbox"], [data-testid="stSlider"], [data-testid="stMultiSelect"], [data-testid="stDateInput"], [data-testid="stButton"] {
            cursor: pointer;
        }

        /* Text cursor for text inputs */
        input[type="text"], textarea {
            cursor: text;
        }


        

        /* Style for the "Running..." indicator */
        [data-testid="stStatusWidget"] > div {
            /* Make the spinner more prominent */
            border: 4px solid rgba(255, 255, 255, 0.2); /* Lighter border */
            border-top: 4px solid #ffffff; /* White active color */
            border-radius: 50%;
            width: 32px; /* Slightly larger */
            height: 32px;
            animation: spin 1s linear infinite;
        }

        /* Keep the text white */
        [data-testid="stStatusWidget"] div[role="status"] {
            color: #ffffff;
            font-weight: bold;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }


        
        /* (Kept from your original style.py,
           with a slight blur for a nicer effect) */

        .bubbles {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 0; /* Behind content */
            pointer-events: none; /* Make sure bubbles don't block clicks */
        }

        .bubbles li {
            position: absolute;
            list-style: none;
            display: block;
            width: 20px;
            height: 20px;
            background: rgba(255, 255, 255, 0.2); /* Light, translucent white */
            animation: animate-bubbles 25s linear infinite;
            bottom: -150px; /* Start from the bottom */

            /* New styles for a softer look */
            filter: blur(1px);
            box-shadow: 0 0 10px rgba(255, 255, 255, 0.2),
                        0 0 20px rgba(255, 255, 255, 0.1);
        }

        /* Bubble variations (same as your original file) */
        .bubbles li:nth-child(1) { left: 25%; width: 80px; height: 80px; animation-delay: 0s; }
        .bubbles li:nth-child(2) { left: 10%; width: 20px; height: 20px; animation-delay: 2s; animation-duration: 12s; }
        .bubbles li:nth-child(3) { left: 70%; width: 20px; height: 20px; animation-delay: 4s; }
        .bubbles li:nth-child(4) { left: 40%; width: 60px; height: 60px; animation-delay: 0s; animation-duration: 18s; }
        .bubbles li:nth-child(5) { left: 65%; width: 20px; height: 20px; animation-delay: 0s; }
        .bubbles li:nth-child(6) { left: 75%; width: 110px; height: 110px; animation-delay: 3s; }
        .bubbles li:nth-child(7) { left: 35%; width: 150px; height: 150px; animation-delay: 7s; }
        .bubbles li:nth-child(8) { left: 50%; width: 25px; height: 25px; animation-delay: 15s; animation-duration: 45s; }
        .bubbles li:nth-child(9) { left: 20%; width: 15px; height: 15px; animation-delay: 2s; animation-duration: 35s; }
        .bubbles li:nth-child(10) { left: 85%; width: 150px; height: 150px; animation-delay: 0s; animation-duration: 11s; }

        @keyframes animate-bubbles {
            0% {
                transform: translateY(0) rotate(0deg);
                opacity: 1;
                border-radius: 0;
            }
            100% {
                transform: translateY(-1000px) rotate(720deg);
                opacity: 0;
                border-radius: 50%;
            }
        }
        
        /* Ensure Streamlit content is on top of the bubbles */
        [data-testid="stBlock"], [data-testid="stSidebar"] {
            z-index: 1;
            position: relative;
        }
        </style>
        
        <ul class="bubbles">
            <li></li> <li></li> <li></li> <li></li> <li></li>
            <li></li> <li></li> <li></li> <li></li> <li></li>
        </ul>
        """,
        unsafe_allow_html=True
    )
