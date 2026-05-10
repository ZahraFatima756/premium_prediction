Premium Prediction API 🚀
This is a deployment-focused learning project designed to practice the end-to-end process of taking a machine learning script and turning it into a production-ready API.

The project uses a simplified "toy" dataset (100 rows) to keep the focus entirely on Model Deployment, API Architecture, and MLOps foundations rather than complex model tuning.

🏗️ Project Architecture
The project is structured to separate concerns, making it easier to maintain and scale:

FastAPI: Handles the high-performance web framework.

Pydantic: Used for strict data validation and schema definition.

Pickle: Used for model serialization and loading.

Streamlit: (Optional) A simple frontend to interact with the API.

📂 Folder Structure
Plaintext
PREMIUM-PREDICTION/
├── config/              # Configuration logic (e.g., city tiers)
├── model/               # Serialized .pkl model files
├── schema/              # Pydantic models for Input/Output validation
├── app.py               # Main FastAPI entry point
├── predict.py           # Inference logic
├── requirements.txt     # Project dependencies
└── .gitignore           # Keeps the repo clean
🚀 Getting Started
1. Clone the repository
Bash
git clone https://github.com/your-username/premium-prediction.git
cd premium-prediction
2. Create and Activate Virtual Environment
Bash
# For Windows
python -m venv venv
venv\Scripts\activate
3. Install Dependencies
Bash
pip install -r requirements.txt
4. Run the API
Bash
uvicorn app:app --reload
The API will be available at http://127.0.0.1:8000. You can access the interactive Swagger documentation at http://127.0.0.1:8000/docs.

🛠️ Key Learning Objectives
Environment Isolation: Managing dependencies via venv and requirements.txt.

API Schema Design: Defining how data enters and leaves the system using Pydantic.

Inference Pipeline: Loading a saved model and performing real-time predictions.

Repository Hygiene: Implementing professional .gitignore practices and structured folder hierarchies.

📝 Dataset Note
The insurance.csv included is a small-scale dataset intended for testing deployment workflows and is not representative of a production-scale predictive model.