from src.logger import logging
from src.exception import CustomException
from src.utils import load_json,pretty_write_json

from src.utils import important_keys
from src.getting_features import splitting_totalNutrients
from src.components.EDAMAM_recipe_and_diet_api import make_request
import time

import json
import sys
import os
from dataclasses import dataclass

import pandas


def export_existing_response():
    pretty_write_json(list_of_dicts,os.path.join("artifacts" , "all in list6.json"))
    print("exported final response as requests done")
    logging.info("no more requests available ...")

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
            json_data = load_json(self.edammam_data_config.raw_json_file).get("hits",export_existing_response)
            #pretty_write_json(json_data , os.path.join("artifacts" , "hits.json"))
            #print(f'lenght of the data in {len(json_data)}')
            return json_data
            
        except Exception as e:
            raise CustomException(e,sys)
    
    def extract_features(self , json_data_list):
        try:
            list_of_dicts_this_run=[]
            for i in range(len(json_data_list)):
                a=json_data_list[i]["recipe"]
                #pretty_write_json(a,os.path.join("artifacts" , "hits elements.json"))
                #print(a)
                #all_keys = [key for key in a.keys()]
                b=dict()
                for key,val in a.items():
                    if key in important_keys:
                        b[key] = val
                b=splitting_totalNutrients(b)
                list_of_dicts_this_run.append(b)
                logging.info(f"entry {i+1} features extracted")
            return list_of_dicts_this_run
            #pretty_write_json(list_of_dicts,os.path.join("artifacts" , "first twenty entries.json"))

        except Exception as e:
            raise CustomException(e,sys)


if __name__ == "__main__":
    edamam_data= EDAMAMData()
    edamam_data.get_structure_info()
    list_of_dicts = []
    for i in range(450):
        make_request()        
        json_data = edamam_data.get_info()
        l2 = edamam_data.extract_features(json_data)
        list_of_dicts.extend(l2)
        print(len(list_of_dicts))
        #time.sleep(0.5)
        logging.info(f"the list of dict contains data about the first{(i+2)*20}")
    pretty_write_json(list_of_dicts,os.path.join("artifacts" , "all in list6.json"))

    
