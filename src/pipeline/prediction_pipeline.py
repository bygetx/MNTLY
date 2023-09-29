from src.config.configuration import ConfigurationManager
from src.components.transform_model_obesity import CustomTransformer, Transform_Model_Obesity
import pandas as pd


class PredictPipeline:
    def __init__(self):
        self.config = ConfigurationManager().get_Transform_Model_ObesityConfig()

    def get_mifflin(self, w, h, a, g):
        male = (10*w) + (6.25*h) - (5*a) + 5
        female = (10*w) + (6.25*h) - (5*a) - 161
        return male if (g == "Male") else female

    def get_HARRIS(self, w, h, a, g):
        male = 88.362 + (13.397*w) + (4.799*h) - (5.677*a)
        female = 447.593 + (9.247*w) + (3.098*h) - (4.330*a)
        return male if (g == "Male") else female

    def get_bmr(self, data):
        weight, height, age, gender = data["Weight"].iloc[0], data["Height"].iloc[0] * \
            100, data["Age"].iloc[0], data["Gender"].iloc[0]
        bmr_MIFFLIN = self.get_mifflin(weight, height, age, gender)
        bmr_HARRIS = self.get_HARRIS(weight, height, age, gender)
        return ((bmr_HARRIS + bmr_MIFFLIN)/2, bmr_MIFFLIN, bmr_HARRIS)

    def map_faf(self, faf):
        match faf:
            case x if x <= 1:
                return 1.2
            case x if 1 < x <= 4:
                return 1.2 + ((x - 1) / 3) * 0.7
            case _:
                return 1.9

    def get_active_cal_burn(self, series, *args):
        args = list(args)
        activity_freq = series["FAF"].iloc[0]
        activity_freq = self.map_faf(activity_freq)
        return (args[0]*activity_freq, args[1]*activity_freq, args[2]*activity_freq)

    def predict(self, data):
        series = pd.DataFrame(data, index=[0])
        bmr, bmr_mifflin, bmr_harris = self.get_bmr(series)
        active_cal_burn, active_cal_burn_mifflin, active_cal_burn_harris = self.get_active_cal_burn(
            series, bmr, bmr_mifflin, bmr_harris)
        names = ["Automobile", "Bike", "Motorbike",
                 "Public_Transportation", "Walking"]
        for name in names:
            series[name] = series['MTRANS'] == name
        series.drop(["MTRANS"], axis=1, inplace=True)
        custom_transformer = Transform_Model_Obesity(self.config)
        res = custom_transformer.predicting(series)  # type: ignore
        obesity_mapping = {'Insufficient_Weight': 0, 'Normal_Weight': 1, 'Overweight_Level_I': 2,
                           'Overweight_Level_II': 3, 'Obesity_Type_I': 4,  'Obesity_Type_II': 5, 'Obesity_Type_III': 6}
        # Use the code to retrieve the corresponding obesity category
        output = list(obesity_mapping.keys())[int(res[0])]
        to_return = {"output": output, "bmr": bmr, "active_cal_burn": active_cal_burn,
                     "bmr_mifflin": bmr_mifflin, "active_cal_burn_mifflin": active_cal_burn_mifflin, "bmr_harris": bmr_harris, "active_cal_burn_harris": active_cal_burn_harris}
        return to_return
