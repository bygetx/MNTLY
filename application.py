from fastapi import FastAPI, Form, Request
import uvicorn
import sys
import os
from fastapi.templating import Jinja2Templates
from starlette.responses import RedirectResponse
from fastapi.responses import Response
from src.pipeline.prediction_pipeline import PredictPipeline
from pydantic import BaseModel
from enum import Enum
from src.extra_files.exception import CustomException
from src.app_specific.advisor import Advisor


def get_msg(d):
    message = f'am a {d["Gender"]},{round(d["Age"])} old,classified as {d["output"]} with a BMI of {round(d["Weight"]/((d["Height"])**2),1)},i do around {round(d["FAF"])} days physical activities a week '
    if d["family_history_with_overweight"] == "yes":
        message += ',i have a family history with overweight'
    if d["FAVC"] == "yes":
        message += ',i consume high calory food frequently'
    message += f',i eat {d["NCP"]} meals a day and i {d["CAEC"]} eat food between them'
    if d["SMOKE"] == "yes":
        message += ', i am a smoker'
    message += f', i {d["CALC"]} consume alcohol and {d["TUE"]} hours use tech daily, i use {d["MTRANS"]} for transportation'
    if d["SCC"] == "no":
        message += ',i do not control my calories intake'
    message += f', {d["text"]}'
    return message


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
    text: str


templates = Jinja2Templates("templates")


@app.get('/', tags=["authentication"])
async def index():
    return RedirectResponse(url="/docs")


# Define a route that renders the template


@app.get("/render-template/")
async def render_template(request: Request):
    context = {
        "request": request,
        "title": "FastAPI + Jinja2",
        "name": "John",
        "message": "Welcome to FastAPI with Jinja2!",
    }
    return templates.TemplateResponse("temp.html", {"request": request, **context})


@app.get('/train')
async def training():
    try:
        os.system("python main.py")
        return Response("training successful !!")
    except Exception as e:
        return Response(f"error occured :  {e}")


@app.post("/predict")
async def predict_route(Gender: str = Form(description="Sex", enum=["Male", "Female"], default="Male"),
                        Age: float = Form(description="Age", default=23),
                        Height: float = Form(
                            description="Height in meters", default=1.73),
                        Weight: float = Form(
                            description="Weight in kg", default=63),
                        family_history_with_overweight: str = Form(
                            description="is overweight common in the family?", enum=["yes", "no"], default="no"),
                        FAVC: str = Form(
                            description="Do u consume high calory food frequently?", enum=["yes", "no"], default="no"),
                        FCVC: float = Form(
                            description="how many meals do u usually eat vegetables?", default=1),
                        NCP: float = Form(
                            description="Number of main meals a day", default=2),
                        CAEC: str = Form(description="how often u eat food between meals", enum=[
                            "no", "Sometimes", "Frequently", "Always"], default="Frequently"),
                        SMOKE: str = Form(
                            description="smoker?", enum=["yes", "no"], default="no"),
                        CH2O: float = Form(
                            description="liters of water u dring a day", default=2),
                        SCC: str = Form(description="do u monitor the calories u consume daily",
                                        enum=["yes", "no"], default="no"),
                        FAF: float = Form(
                            description="frequency of days a week that u often have physical activity", default=1),
                        TUE: float = Form(
                            description="Hours of use of tech devices daily", default=3),
                        CALC: str = Form(description="frequency of alcohol intake", enum=[
                            "no", "Sometimes", "Frequently", "Always"], default="no"),
                        MTRANS: str = Form(description="Means of transportation used regularly", enum=["Automobile", "Bike", "Motorbike", "Public_Transportation", "Walking"], default="Walking"), text: str = Form(default="", description='any additional info???')):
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
                          MTRANS=MTRANS,
                          text=text)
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
        d = obj.predict(dict(input))
        if not (os.path.exists(os.path.join("artifacts", "application"))):
            os.makedirs(os.path.join(
                "artifacts", "application"), exist_ok=True)
        col_names = ""
        for i in [dict(input), d]:
            keys_i = [key for key in i.keys()]
            key_str = ",".join(keys_i).replace("\"", "")
            col_names += key_str + ","
        col_names = col_names[:-1]
        a = ",".join(str(value) for value in dict(input).values())
        b = ",".join(str(value) for value in d.values())
        with open(os.path.join("artifacts", "application", "personal_data_obesity_level.csv"), "w") as f:
            f.write(col_names + "\n" + f"{a} , {b}\n")

        # custom line to remove later
        a = d.copy()
        a.update(dict(input))
        return d
    except Exception as e:
        raise CustomException(e, sys)  # type: ignore


@app.get("/predict/advisory")
async def recommendations():
    try:
        obj2 = Advisor()
        output = obj2.get_advice()
        return output
    except Exception as e:
        raise CustomException(e, sys)  # type: ignore


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
