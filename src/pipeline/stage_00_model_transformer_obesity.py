from src.config.configuration import ConfigurationManager
from src.components.transform_model_obesity import Transform_Model_Obesity
import pandas as pd
import sys



class make_transformer_and_model_obesity:
    def __init__(self):
        pass
    def main(self):
        config = ConfigurationManager()
        transform_model_obesity_config = config.get_Transform_Model_ObesityConfig()

        transform_model_obesity = Transform_Model_Obesity(transform_model_obesity_config)

        a , scaler=transform_model_obesity.train()