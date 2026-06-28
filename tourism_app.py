import os
import streamlit as stream_ui
from google import genai

# 1. Google AI Studio API Key Configuration (Safer Local Fallback)
try:
    if "GEMINI_API_KEY" in stream_ui.secrets:
        os.environ["GEMINI_API_KEY"] = stream_ui.secrets["GEMINI_API_KEY"]
    else:
        os.environ["GEMINI_API_KEY"] = "AQ.Ab8RN6JBvbojHOZmve7KCvuuofwuS43XzKfVhUDBpYNn2mCPYg"
except Exception:
    # Local ga secrets file lekapothe standard error raకుండా matching direct fallback setup
    os.environ["GEMINI_API_KEY"] = "AQ.Ab8RN6JBvbojHOZmve7KCvuuofwuS43XzKfVhUDBpYNn2mCPYg"

client = genai.Client()

# 2. Web App Page Title Setup
stream_ui.set_page_config(page_title="AI Tourism Guide", page_icon="✈️")
stream_ui.title("🌍 Smart AI Tourism Guide")
stream_ui.write("Enter a destination or historical place name to get custom travel plans!")

# 3. System Prompt Architecture (AI ki rules set cheyadam)
system_instruction = """
You are an expert, local, and friendly AI Travel Guide. 
When a user asks about a place, provide information in the following structured format:
1. Best time to visit.
2. Top 3 must-visit spots or hidden gems.
3. Local food recommendations.
Respond in clear, friendly English with a few local touch words if applicable.
"""

# 4. User Interface Elements
destination = stream_ui.text_input("Where do you want to travel?", placeholder="e.g., Araku Valley, Tirupati, Paris")
days = stream_ui.slider("Number of days planning:", min_value=1, max_value=7, value=3)

# 5. Execute Action on Button Click
if stream_ui.button("Generate My Travel Guide 🚀"):
    if destination.strip() == "":
        stream_ui.warning("Please enter a destination name first!")
    else:
        with stream_ui.spinner("Planning your itinerary... Please wait..."):
            # Combining configuration metrics with user query
            full_prompt = f"{system_instruction}\n\nPlan a detailed {days}-day trip to {destination}."
            
            try:
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=full_prompt,
                )
                
                # Display output inside a clean layout box
                stream_ui.success(f"Here is your custom guide for {destination}:")
                stream_ui.markdown(response.text)
                
            except Exception as error_msg:
                stream_ui.error(f"Something went wrong: {error_msg}")