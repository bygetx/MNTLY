import json
import sys
from src.logger import logging
from src.exception import CustomException



def load_json(file_path):
    try:
        with open(file_path, "r") as json_file:
            json_data = json.load(json_file)
            logging.info(f"json file loaded successfully from path [{file_path}]")
            return json_data
    except Exception as e:
         raise CustomException(e,sys)
    

def pretty_write_json(data ,file_path):
        try:
            with open(file_path, "w") as output_file:
                json.dump(data, output_file, indent=4)
                logging.info(f"json file saved successfully from path [{file_path}]")
        except Exception as e:
             raise CustomException(e,sys)
        

important_keys = ["label" , "source" , "shareAs" , "yield" , 'dietLabels' ,'healthLabels', 'cautions',"ingredientLines","calories","totalWeight","totalTime" ,"cuisineType","mealType","dishType","totalNutrients","digest" ]