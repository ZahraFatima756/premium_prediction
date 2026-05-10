from schema.prediction_response import PredictionResponse
from fastapi import FastAPI
from schema.user_input import UserInput
from fastapi.responses import JSONResponse, HTMLResponse
from predict import predict_output, model, MODEL_VERSION

app = FastAPI()

@app.get('/', response_class=HTMLResponse)
def home():

    return """
    <html>
        <head>
            <title>Insurance Premium</title>
        </head>
        <body>
            <div>
                <h1>Insurance Premium Predictor</h1>
                <p>Welcome to your smart insurance tool 🚀</p>
            </div>
        </body>
    </html>
    """

@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    try:
        prediction = predict_output(user_input)

        return JSONResponse(
            status_code=200,
            content={'predicted_category': prediction}
        )

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=str(e)
        )

# for aws services 'machine readable'
@app.get('/health')
def health_check():
    return {
        'status': 'OK',
        'version': MODEL_VERSION,
        'model_loaded': model is not None
    }