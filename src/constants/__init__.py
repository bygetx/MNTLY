from pathlib import Path
import os


TRANSFORMER_PATH= Path(os.path.join("artifacts" , "transformer_model" , "scaler_obesity.pkl"))
MODEL_PATH = Path(os.path.join("artifacts" , "transformer_model" , "model_obesity.pkl"))
DATA_PATH= Path(os.path.join("data" , "get_obesity.csv"))
LGB_TRAIN_PARAMS = {"spec_class": "sklearn","class_name": "LightGBMClassifier","module": "automl.client.core.common.model_wrappers","param_args": [],"param_kwargs": {"min_data_in_leaf": 20},"prepared_kwargs": {}} 
TRANSFORMATION_PARAMS={"spec_class": "preproc","class_name": "MaxAbsScaler","module": "sklearn.preprocessing","param_args": [],"param_kwargs": {},"prepared_kwargs": {}}
