import streamlit as st
# import os
# import yaml
# from yaml.loader import SafeLoader
from pathlib import Path
import streamlit_authenticator as stauth 
# from src.pipeline.prediction_pipeline import PredictPipeline
from application import InputData
from app_utils import *
# from src.app_specific.advisor import Advisor
from src.extra_files.utils import load_yaml
st.set_page_config(layout="wide")


# USER AUTHENTICATION
file_path = Path(__file__).parent/"accounts.yaml"
    
config = load_yaml(file_path)

authenticator = stauth.Authenticate(
    config['credentials'],#type:ignore 
    config['cookie']['name'],#type:ignore 
    config['cookie']['key'],#type:ignore 
    config['cookie']['expiry_days'],#type:ignore 
    config['preauthorized']#type:ignore 
)

name , authentication_status , username = authenticator.login('login' , "main")


if authentication_status == False:
    st.error('Username/password is incorrect')
elif authentication_status == None:
    st.warning('Please enter your username and password')
elif authentication_status == True:
    #logout button:
    

    st.sidebar.title(f'Welcome {name.capitalize()} to Your Health Center')
    authenticator.logout("Logout", "sidebar")
    # Collecting user inputs
    Gender = st.sidebar.selectbox('Sex', ["Male", "Female"])
    Age = st.sidebar.number_input('Age', 1, 150)
    Height = st.sidebar.number_input('Height in meters', 0.1, 3.0)
    Weight = st.sidebar.number_input('Weight in kg', 1, 500)
    family_history_with_overweight = st.sidebar.selectbox('Is overweight common in the family?', ["yes", "no"])
    FAVC = st.sidebar.selectbox('Do you consume high calorie food frequently?', ["yes", "no"])
    FCVC = st.sidebar.number_input('How many meals do you usually eat vegetables?', 1, 10)
    NCP = st.sidebar.number_input('Number of main meals a day', 1, 10)
    CAEC = st.sidebar.selectbox('How often do you eat food between meals?', ["no", "Sometimes", "Frequently", "Always"])
    SMOKE = st.sidebar.selectbox('Are you a smoker?', ["yes", "no"])
    CH2O = st.sidebar.number_input('Liters of water you drink a day', 0.1, 5.0)
    SCC = st.sidebar.selectbox('Do you monitor the calories you consume daily?', ["yes", "no"])
    FAF = st.sidebar.number_input('Frequency of days a week that you often have physical activity', 1, 7)
    TUE = st.sidebar.number_input('Hours of use of tech devices daily', 1, 24)
    CALC = st.sidebar.selectbox('Frequency of alcohol intake', ["no", "Sometimes", "Frequently", "Always"])
    MTRANS = st.sidebar.selectbox('Means of transportation used regularly', ["Automobile", "Bike", "Motorbike", "Public_Transportation", "Walking"])
    text = st.sidebar.text_input('Any additional info?', '')

    if st.sidebar.button('Apply'):
        # Mocking the prediction process
        input = InputData(Gender=Gender, # type: ignore
                            Age=Age,
                            Height=Height,
                            Weight=Weight,
                            family_history_with_overweight=family_history_with_overweight,# type: ignore
                            FAVC=FAVC,# type: ignore
                            FCVC=FCVC,
                            NCP=NCP,
                            CAEC=CAEC,# type: ignore
                            SMOKE=SMOKE,# type: ignore
                            CH2O=CH2O,
                            SCC=SCC,# type: ignore
                            FAF=FAF,
                            TUE=TUE,
                            CALC=CALC,# type: ignore
                            MTRANS=MTRANS, # type: ignore
                            text=text)

        
        d_displayed = get_preds(input)
        output = advised()

        expander = st.expander('Results', expanded=True)
        for key, value in d_displayed.items():
            expander.text(f"{key}: {value}")
        st.title("Advices")
        expander = st.expander("Advices",expanded=True)
        lines = output[output.find("\n\n"):].strip().splitlines() 
        for line in lines:
            expander.write(line)

        expander = st.expander('chat (under development)')
        expander.write("We appreciate your enthusiasm and interest in our upcoming chat feature, currently under development. At MNTLY, we understand the value of seamless communication and are dedicated to delivering a high-quality chat experience for our valued clients. While we recognize the anticipation for this feature, ensuring its optimal performance and reliability is our top priority. Our development team is diligently working to refine and enhance every aspect of the chat functionality to meet and exceed your expectations. We sincerely apologize for any inconvenience caused by the wait, and we assure you that the final product will be well worth it. We thank you for your patience and understanding as we strive to provide you with a feature that elevates your interaction with our platform to new heights. Stay tuned for updates, and we look forward to bringing you an exceptional chat experience soon.")

        

