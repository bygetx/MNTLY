from src.logger import logging
from src.exception import CustomException
from src.utils import load_json,pretty_write_json

from src.utils import important_keys
from src.getting_features import splitting_totalNutrients


import json
import sys
import os
from dataclasses import dataclass

import pandas

@dataclass
class EDAMAMDataConfig():
    raw_json_file:str = os.path.join("artifacts" , "response.json")
    info_file:str  = os.path.join("artifacts" , 'data structure.json')


class EDAMAMData():
    def __init__(self):
        self.edammam_data_config = EDAMAMDataConfig()



    def get_structure_info(self):
        try:

            json_data = load_json(self.edammam_data_config.raw_json_file)

            pretty_write_json(json_data , self.edammam_data_config.info_file)
                
        except Exception as e:
            raise CustomException(e,sys)
        



    def get_info(self):
        try:
            json_data = load_json(self.edammam_data_config.raw_json_file)["hits"]
            pretty_write_json(json_data , os.path.join("artifacts" , "hits.json"))
            print(f'lenght of the data in {len(json_data)}')
            return json_data
            
        except Exception as e:
            raise CustomException(e,sys)
    
    def to_df(self , json_data_list):
        try:
            a=json_data_list[0]["recipe"]
            pretty_write_json(a,os.path.join("artifacts" , "hits elements.json"))
            #print(a)
            all_keys = [key for key in a.keys()]

            b=dict()
            for key,val in a.items():
                if key in important_keys:
                    b[key] = val
            b=splitting_totalNutrients(b)
            pretty_write_json(b,os.path.join("artifacts" , "hits elements after splitting_totalNutrients .json"))

        except Exception as e:
            raise CustomException(e,sys)


if __name__ == "__main__":
    edamam_data= EDAMAMData()
    edamam_data.get_structure_info()
    json_data = edamam_data.get_info()
    edamam_data.to_df(json_data)