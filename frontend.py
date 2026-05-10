import streamlit as st
import requests

API_URL = "http://localhost:8000/predict" 

st.title("Insurance Premium Category Predictor")
st.markdown("Enter your details below:")

# Input fields
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0)
smoker = st.selectbox("Are you a smoker?", options=[True, False])
city = st.text_input("City", value="Okara")
occupation = st.selectbox(
    "Occupation",
    ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
)

if st.button("Predict Premium Category"):
    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        response = requests.post(API_URL, json=input_data)
        
        if response.status_code == 200:
            result = response.json()
            
            # The logic fix: Look for 'predicted_category' directly in result
            if "predicted_category" in result:
                category = result["predicted_category"]
                st.success(f"Predicted Insurance Premium Category: **{category}**")
                
                # Check for optional fields before trying to display them
                if "confidence" in result:
                    st.write(f"🔍 Confidence: {result['confidence']:.2f}")
                
                if "class_probabilities" in result:
                    st.write("📊 Class Probabilities:")
                    st.json(result["class_probabilities"])
            else:
                st.warning("Prediction key not found in the response.")
                st.json(result)
        else:
            # This handles actual errors (404, 500, etc.)
            st.error(f"API Error: {response.status_code}")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error("❌ Could not connect to the FastAPI server. Make sure it's running at localhost:8000.")




# import streamlit as st
# import requests

# # ---------------- PAGE CONFIG ---------------- #
# st.set_page_config(
#     page_title="Insurance Premium Predictor",
#     page_icon="💎",
#     layout="centered"
# )

# API_URL = "http://localhost:8000/predict"

# # ---------------- CUSTOM CSS ---------------- #
# st.markdown("""
# <style>

# .main {
#     background-color: #f5f7fb;
# }

# .block-container {
#     padding-top: 2rem;
#     padding-bottom: 2rem;
# }

# h1 {
#     color: #111827;
#     text-align: center;
#     font-weight: 800;
# }

# .stButton > button {
#     width: 100%;
#     background: linear-gradient(90deg, #2563eb, #1d4ed8);
#     color: white;
#     border: none;
#     border-radius: 12px;
#     height: 3.2em;
#     font-size: 18px;
#     font-weight: 700;
#     transition: 0.3s ease;
# }

# .stButton > button:hover {
#     transform: scale(1.01);
#     background: linear-gradient(90deg, #1d4ed8, #1e40af);
# }

# .result-card {
#     background: white;
#     padding: 30px;
#     border-radius: 20px;
#     margin-top: 25px;
#     box-shadow: 0px 6px 20px rgba(0,0,0,0.08);
#     border-left: 8px solid #2563eb;
# }

# .result-heading {
#     font-size: 22px;
#     font-weight: 700;
#     color: #1e3a8a;
#     margin-bottom: 10px;
# }

# .result-category {
#     font-size: 42px;
#     font-weight: 900;
#     color: #16a34a;
#     margin-bottom: 15px;
# }

# .result-text {
#     font-size: 18px;
#     color: #374151;
# }

# </style>
# """, unsafe_allow_html=True)

# # ---------------- TITLE ---------------- #
# st.title("💎 Insurance Premium Category Predictor")
# st.markdown("### Enter customer details below")

# # ---------------- INPUT FORM ---------------- #
# with st.form("prediction_form"):

#     age = st.number_input(
#         "Age",
#         min_value=1,
#         max_value=119,
#         value=30
#     )

#     weight = st.number_input(
#         "Weight (kg)",
#         min_value=1.0,
#         value=65.0
#     )

#     height = st.number_input(
#         "Height (m)",
#         min_value=0.5,
#         max_value=2.5,
#         value=1.7
#     )

#     income_lpa = st.number_input(
#         "Annual Income (LPA)",
#         min_value=0.1,
#         value=10.0
#     )

#     smoker = st.selectbox(
#         "Are you a smoker?",
#         options=[True, False]
#     )

#     city = st.text_input(
#         "City",
#         value="Okara"
#     )

#     occupation = st.selectbox(
#         "Occupation",
#         [
#             'retired',
#             'freelancer',
#             'student',
#             'government_job',
#             'business_owner',
#             'unemployed',
#             'private_job'
#         ]
#     )

#     submit_button = st.form_submit_button(
#         "Predict Premium Category"
#     )

# # ---------------- PREDICTION ---------------- #
# if submit_button:

#     input_data = {
#         "age": age,
#         "weight": weight,
#         "height": height,
#         "income_lpa": income_lpa,
#         "smoker": smoker,
#         "city": city,
#         "occupation": occupation
#     }

#     try:

#         response = requests.post(
#             API_URL,
#             json=input_data
#         )

#         # ---------------- SUCCESS ---------------- #
#         if response.status_code == 200:

#             result = response.json()

#             category = result.get(
#                 "predicted_category",
#                 "Unknown"
#             )

#             confidence = result.get(
#                 "confidence",
#                 0.0
#             )

#             probabilities = result.get(
#                 "class_probabilities",
#                 {}
#             )

#             # ---------- RESULT CARD ---------- #
#             st.markdown(f"""
#             <div class="result-card">

#                 <div class="result-heading">
#                     Prediction Result
#                 </div>

#                 <div class="result-category">
#                     {category}
#                 </div>

#                 <div class="result-text">
#                     🔍 Confidence Score:
#                     <b>{confidence:.2f}</b>
#                 </div>

#             </div>
#             """, unsafe_allow_html=True)

#             # ---------- PROBABILITIES ---------- #
#             if probabilities:

#                 st.markdown("## 📊 Probability Breakdown")

#                 for label, prob in probabilities.items():

#                     st.write(
#                         f"### {label} ({prob:.2f})"
#                     )

#                     st.progress(float(prob))

#         # ---------------- API ERROR ---------------- #
#         else:

#             st.error(
#                 f"API Error: {response.status_code}"
#             )

#             st.code(response.text)

#     # ---------------- CONNECTION ERROR ---------------- #
#     except requests.exceptions.ConnectionError:

#         st.error(
#             "❌ Could not connect to FastAPI server.\n\n"
#             "Make sure your backend is running on localhost:8000"
#         )

#     # ---------------- UNKNOWN ERROR ---------------- #
#     except Exception as e:

#         st.error(
#             f"Unexpected Error: {str(e)}"
#         )