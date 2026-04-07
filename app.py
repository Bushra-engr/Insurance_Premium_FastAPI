from fastapi import FastAPI
from fastapi.responses import JSONResponse
from model.predict import predict_output,model,MODEL_VERSION
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse


app=FastAPI()

#pydantic model to validate incoming data

    
@app.get("/")
def root():
    return {
        "message":"Insurance Prediction API"
    }

@app.get("/health")  #for aws as they check the health end point while deploying on cloud server
def health_check():
    return {
        "status":"OK",
        'version':MODEL_VERSION,
        'model_loaded':model is not None
    }
        
        
@app.post("/predict",response_model=PredictionResponse)
def predict_premium(data:UserInput):
    input_df={
        'income_lpa':data.income_lpa,
        'occupation':data.occupation,
        'bmi':data.bmi,
        'age_group':data.age_group,
        'lifestyle_risk':data.lifestyle_risk,
        'city_tier':data.city_tier
    }

    try:
        prediction=predict_output(input_df)
        return JSONResponse(
        status_code=200,
        content=prediction)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=str(e)
        )
    