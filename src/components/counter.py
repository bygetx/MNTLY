from src.utils import load_json
import os
from src.exception import CustomException
import sys
def counting(file):
    try:
        list_of_dicts = load_json(os.path.join("artifacts" , file ))
        uniques = []
        for j in list_of_dicts:
            if j.get("label") not in uniques:
                uniques.append(j.get("label"))
        print(uniques)
        print(len(uniques))
    except Exception as e:
        raise CustomException(e,sys)
    
if __name__ == "__main__":
    counting(file = "all in list5.json")
