import os
import csv
from src.pipeline.prediction_pipeline import PredictPipeline
from src.app_specific.advisor import Advisor



app_dir_path = os.path.join("artifacts", "application")
personal_data_obesity_level_path = os.path.join(app_dir_path, "personal_data_obesity_level.csv")


def create_directory_if_not_exists(path):
    if not (os.path.exists(path)):
        os.makedirs(os.path.join("artifacts", "application"), exist_ok=True)
        

def write_dict_to_csv(merged_dict, file_path):
    with open(file_path, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=merged_dict.keys())
        writer.writeheader()
        writer.writerow(merged_dict)

def get_preds(input):
    obj = PredictPipeline()
    d = obj.predict(dict(input))
    create_directory_if_not_exists(app_dir_path)
    merged_dict = {**dict(input), **d},#returns tuple
    write_dict_to_csv(merged_dict[0] , personal_data_obesity_level_path)
    d_displayed = dict()
    d_displayed["classified as"] = d["output"]
    d_displayed["BMR(basal metabolic rate)"] = d["bmr"]
    d_displayed["active cal burn"] = d["active_cal_burn"]
    return d_displayed

def advised() -> str:
    obj2 = Advisor()
    output = obj2.get_advice()
    return output
        