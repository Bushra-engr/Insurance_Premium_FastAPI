import pickle
import pandas as pd 

with open('model/model.pkl','rb') as f:
    model=pickle.load(f)


MODEL_VERSION='1.0.0' # this can be extracted from ML FLOW Which tracks the model version and changes but this is just an example to show how do we deploy model at production level

class_labels=model.classes_.tolist()

def predict_output(user_input:dict)->str:
    
    df=pd.DataFrame([user_input])
    
    predict_class=model.predict(df)[0]

    probabilities=model.predict_proba(df)[0]
    confidence=max(probabilities)
    
    class_probs=dict(zip(class_labels,map(lambda p :round(p,4),probabilities)))
    
    
    return {
        "Predicted_Category":predict_class,
        "Confidence":round(confidence),
        "Class_Probabilties":class_probs
    }