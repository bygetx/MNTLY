import sys
import os
import selenium


from src.logger import logging
from src.exception import CustomException

try:
    pass
except Exception as e:
    raise CustomException(e,sys)