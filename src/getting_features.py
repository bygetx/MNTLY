import numpy as np
import sys
from src.helpers_of_framing import switch
from src.logger import logging
from src.exception import CustomException


def splitting_totalNutrients(data):
    try:
        totalNutrients = data["totalNutrients"]
        for key,val in totalNutrients.items():
            print(key)
            data[switch(key)] = val["quantity"]
        del data["totalNutrients"]
        logging.info("totalNutrients split successfully")
        return data
    except Exception as e:
        raise CustomException(e,sys)
        