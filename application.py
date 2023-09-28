from fastapi import FastAPI, Form
import uvicorn
import sys
import os
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse
from fastapi.responses import Response
from src.pipeline.prediction_pipeline import PredictPipeline
from pydantic import BaseModel
from enum import Enum

text: str = "Predict Obesity"

app = FastAPI()


# class GenderEnum(str, Enum):
#     Male = "Male"
#     Female = "Female"


# class yesno(str, Enum):
#     yes = "yes"
#     no = "no"


# class frequency(str, Enum):
#     no = 'no'
#     Sometimes = 'Sometimes'
#     Frequently = 'Frequently'
#     Always = 'Always'


# class mtrans(str, Enum):
#     Automobile = "Automobile"
#     Bike = "Bike"
#     Motorbike = "Motorbike"
#     Public_Transportation = "Public_Transportation"
#     Walking = "Walking"


# class obeslvl(str, Enum):
#     Insufficient_Weight = 'Insufficient_Weight'
#     Normal_Weight = 'Normal_Weight'
#     Overweight_Level_I = 'Overweight_Level_I'
#     Overweight_Level_II = 'Overweight_Level_II'
#     Obesity_Type_I = 'Obesity_Type_I'
#     Obesity_Type_II = 'Obesity_Type_II'
#     Obesity_Type_III = 'Obesity_Type_III'


class InputData(BaseModel):
    Gender: str
    Age: float
    Height: float
    Weight: float
    family_history_with_overweight: str
    FAVC: str
    FCVC: float
    NCP: float
    CAEC: str
    SMOKE: str
    CH2O: float
    SCC: str
    FAF: float
    TUE: float
    CALC: str
    MTRANS: str


@app.get('/', tags=["authentication"])
async def index():
    return RedirectResponse(url="/docs")


@app.get('/train')
async def training():
    try:
        os.system("python main.py")
        return Response("training successful !!")
    except Exception as e:
        return Response(f"error occured :  {e}")


@app.post("/predict")
async def predict_route(Gender: str = Form(description="Sex", enum=["Male", "Female"], default="Male"),
                        Age: float = Form(description="Age", default=50),
                        Height: float = Form(
                            description="Height in meters", default=1.66),
                        Weight: float = Form(
                            description="Weight in kg", default=80),
                        family_history_with_overweight: str = Form(
                            description="is overweight common in the family?", enum=["yes", "no"], default="no"),
                        FAVC: str = Form(
                            description="Do u consume high calory food frequently?", enum=["yes", "no"], default="yes"),
                        FCVC: float = Form(
                            description="how many meals do u usually eat vegetables?", default=2),
                        NCP: float = Form(
                            description="Number of main meals a day", default=3),
                        CAEC: str = Form(description="how often u eat food between meals", enum=[
                            "no", "Sometimes", "Frequently", "Always"], default="Always"),
                        SMOKE: str = Form(
                            description="smoker?", enum=["yes", "no"], default="yes"),
                        CH2O: float = Form(
                            description="liters of water u dring a day", default=2),
                        SCC: str = Form(description="do u monitor the calories u consume daily",
                                        enum=["yes", "no"], default="no"),
                        FAF: float = Form(
                            description="frequency of days a week that u often have physical activity", default=2),
                        TUE: float = Form(
                            description="Hours of use of tech devices daily", default=2),
                        CALC: str = Form(description="frequency of alcohol intake", enum=[
                            "no", "Sometimes", "Frequently", "Always"], default="Frequently"),
                        MTRANS: str = Form(description="Means of transportation used regularly", enum=["Automobile", "Bike", "Motorbike", "Public_Transportation", "Walking"], default="Public_Transportation")):
    try:
        input = InputData(Gender=Gender,
                          Age=Age,
                          Height=Height,
                          Weight=Weight,
                          family_history_with_overweight=family_history_with_overweight,
                          FAVC=FAVC,
                          FCVC=FCVC,
                          NCP=NCP,
                          CAEC=CAEC,
                          SMOKE=SMOKE,
                          CH2O=CH2O,
                          SCC=SCC,
                          FAF=FAF,
                          TUE=TUE,
                          CALC=CALC,
                          MTRANS=MTRANS)
        # data = {"Gender": Gender,
        #         "Age": Age,
        #         "Height": Height,
        #         "Weight": Weight,
        #         "family_history_with_overweight": family_history_with_overweight,
        #         "FAVC":	FAVC,
        #         "FCVC": FCVC,
        #         "NCP":	NCP,
        #         "CAEC": CAEC,
        #         "SMOKE": SMOKE,
        #         "CH2O": CH2O,
        #         "SCC": SCC,
        #         "FAF": FAF,
        #         "TUE": TUE,
        #         "CALC": CALC,
        #         "MTRANS": MTRANS}

        obj = PredictPipeline()
        text = obj.predict(dict(input))
        return text
    except Exception as e:
        raise e

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
