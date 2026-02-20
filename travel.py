import streamlit as st
import google.generativeai as genai
api_key = "AIzaSyA5FyAVcYa6goObBJdMKVD7jnfOvbPP-DM"
genai.configure(api_key=api_key)
def generative_itinerary(destination, days, nights):
    generation_config = {
        "temperature": 0.4,
        "top_p": 0.95,
        "top_k": 64,
        "max_output_tokens": 8192,
        "response_mime_type": "text/plain",
    }
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config=generation_config,
    )
    chat_session - model.start_chat(
        history: [
            {
                "role": "user",
                "parts": [
                    f"write me a travel itinerary to{destination} for {days} days and {nights} nights",
                ],
            },
        ]
    )
    response = chat_session.send_message(f"create a detailed travel itinerary for {days} days and {nights} nights in {destination}.")
    return response.text
st .title("Travel Itinerary Generator ")
destination = st.text_input("Enter Your desired destination:")
days = st.number_input("Enter the number of days:", min_value=1)
nights = st.number_input("Enter the number of nights:", min_value=0)
if st.button("Generate Itinerary"):
    if destination.strip() and days > 0 and nights >= 0:
        try:
            itinerary = generate_itinerary(destination, days, nights)
            st.text_area("Generated Itinerary:", value=itinerary, height=300)
        except Exception as e:
            st.error(f"An error occured: {e}")
    else:
        st.error("please make sure all inputs are provided and valid.")

