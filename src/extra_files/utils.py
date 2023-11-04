import json
import sys
from src.extra_files.logger import logging
from src.extra_files.exception import CustomException
import os
from pathlib import Path
import yaml

def load_json(file_path):
    try:
        with open(file_path, "r") as json_file:
            json_data = json.load(json_file)
            logging.info(
                f"json file loaded successfully from path [{file_path}]")
            return json_data
    except Exception as e:
        raise CustomException(e, sys)


def pretty_write_json(data, file_path):
    try:
        with open(file_path, "w") as output_file:
            json.dump(data, output_file, indent=4)
            logging.info(f"json file saved successfully in path [{file_path}]")
    except Exception as e:
        raise CustomException(e, sys)


def create_directories(path_to_directories: list, verbose=True):
    """Create list of directories
    Args:
    path_to_directories (list): list of path of directories
    ignore_log(bool , optional): ignore if multiple dirs is to be created. defaults to false"""

    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)
        if verbose:
            logging.info(f"created directory at : {path}")


def get_size(path: Path) -> str:
    """get size in KB
    args:
    path (str): path of file
    returns:
    str: size in KB"""
    size_in_kb = round(os.path.getsize(path)/1024)
    return f"~ {size_in_kb} KB"

def load_yaml(file_path):
    with open(file_path, 'r') as file:
        try:
            config = yaml.load(file, Loader=yaml.FullLoader)
            return config
        except yaml.YAMLError as exc:
            print(exc)



important_keys = ["label", "source", "shareAs", "yield", 'dietLabels', 'healthLabels', 'cautions',
                  "ingredientLines", "calories", "totalWeight", "totalTime", "cuisineType", "mealType", "dishType", "totalNutrients"]
