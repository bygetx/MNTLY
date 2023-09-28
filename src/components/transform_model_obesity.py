
from sklearn.preprocessing import MaxAbsScaler
import pandas as pd
from src.entity import Transform_Model_ObesityConfig
import pickle
from lightgbm import LGBMClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import copy
import os
import sys
import warnings

# Ignore LightGBM warnings


class CustomTransformer():
    def __init__(self):
        self.scaler = MaxAbsScaler()
        pass

    def feature_engineering(self, data: pd.DataFrame):
        data["BMI"] = data["Weight"] / (data["Height"]**2)
        data["Height"] = data["Height"]*100
        data[['Height', 'Weight', 'Age']] = data[[
            'Height', 'Weight', 'Age']].apply(lambda x: round(x))
        return data

    def convert_dtypes(self, data: pd.DataFrame):

        data[['Height', 'Weight', 'Age']] = data[[
            'Height', 'Weight', 'Age']].astype(dtype=int)

        gender_mapping = {'Male': True, 'Female': False}
        data['Gender'] = data['Gender'].map(gender_mapping)
        yes_no_mapping = {"yes": True, "no": False}
        for i in ["family_history_with_overweight", "FAVC", "SMOKE", "SCC"]:
            data[i] = data[i].map(yes_no_mapping)

        frequency_mapping = {'no': 0, 'Sometimes': 1,
                             'Frequently': 2, 'Always': 3}
        if "NObeyesdad" in data.columns:
            obesity_mapping = {'Insufficient_Weight': 0, 'Normal_Weight': 1, 'Overweight_Level_I': 2,
                               'Overweight_Level_II': 3, 'Obesity_Type_I': 4,  'Obesity_Type_II': 5, 'Obesity_Type_III': 6}

            data["NObeyesdad"] = data["NObeyesdad"].map(obesity_mapping)
        for i in ["CAEC", "CALC"]:
            data[i] = data[i].map(frequency_mapping)
        if "MTRANS" in data.columns:
            data_encoded = pd.get_dummies(data['MTRANS'])
            data = pd.concat([data, data_encoded], axis=1)
            data.drop(columns=["Height", "Weight", "MTRANS"], inplace=True)
        else:
            data.drop(columns=["Height", "Weight"], inplace=True)

        return data

    def fit(self, data: pd.DataFrame, *args, **kwargs):

        return self

    def load_scaler(self, scaler_path):
        with open(scaler_path, "rb") as file:
            self.scaler = pickle.load(file)
        return self

    def transform(self, data, scaler_path=None):
        transformed_data = self.feature_engineering(data)
        transformed_data = self.convert_dtypes(transformed_data)
        if "NObeyesdad" in transformed_data.columns:
            column_to_move = transformed_data.pop('NObeyesdad')
            transformed_data['NObeyesdad'] = column_to_move
        if scaler_path == None:
            self.scaler.fit_transform(transformed_data.iloc[:, :-1])
        else:
            with open(scaler_path, 'rb') as f:
                self.scaler = pickle.load(f)
            new_order = ['Gender', 'Age', 'family_history_with_overweight', 'FAVC', 'FCVC',
                         'NCP', 'CAEC', 'SMOKE', 'CH2O', 'SCC', 'FAF', 'TUE', 'CALC', 'BMI',
                         'Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking']
            transformed_data = transformed_data[new_order]
            self.scaler.transform(transformed_data)
        return transformed_data, self.scaler

    def fit_transform(self, data, scaler_path=None):
        transformed_data, self.scaler = self.transform(data, scaler_path)
        return transformed_data, self.scaler


class Transform_Model_Obesity:
    def __init__(self, config: Transform_Model_ObesityConfig):
        self.config = config

    def save_model_scaler(self, model, scaler):
        with open(self.config.transformer_path, "wb") as file:
            pickle.dump(scaler, file)

        with open(self.config.model_path, "wb") as f:
            pickle.dump(model, f)

    def train(self):
        """_summary_

        Returns:
            transformed_data , scaler
        """

        data = pd.read_csv(self.config.data_path)
        model = LGBMClassifier(
            min_child_samples=self.config.lgb_train_params["param_kwargs"]["min_data_in_leaf"], reg_alpha=0.3, reg_lambda=0.3, verbosity=-1)
        # col_names = ['Gender', 'Age', 'family_history_with_overweight', 'FAVC', 'FCVC',
        #             'NCP', 'CAEC', 'SMOKE', 'CH2O', 'SCC', 'FAF', 'TUE', 'CALC', 'BMI',
        #             'Automobile', 'Bike', 'Motorbike', 'Public_Transportation', 'Walking',
        #             'NObeyesdad']
        a = CustomTransformer()
        transformed_data, scaler = a.fit_transform(data)

        y = transformed_data["NObeyesdad"]
        X = transformed_data.drop(["NObeyesdad"], axis=1)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.15, random_state=42)
        model.fit(X_train, y_train)
        self.save_model_scaler(model, scaler)
        predict = model.predict(X_test)
        accuracy = accuracy_score(y_test, predict)  # type: ignore
        print(f"accuracy : \t {accuracy}")
        return transformed_data, scaler

    def predicting(self, series: pd.Series):
        a = CustomTransformer()
        transformed_data, _ = a.fit_transform(
            series, self.config.transformer_path)
        with open(self.config.model_path, 'rb') as f:
            model = pickle.load(f)
        response = model.predict(transformed_data)
        print(f"response : \t {response}")
        return response
