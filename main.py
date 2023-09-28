from src.extra_files.exception import CustomException
from src.extra_files.logger import logger
import sys
from src.pipeline.stage_00_model_transformer_obesity import make_transformer_and_model_obesity


STAGE_NAME="make_transformer_and_model_obesity"
try:
    logger.info(f">>>>>>>>stage {STAGE_NAME} started<<<<<<<<<<<<<<<<<<<<<<<<<")
    data_ingestion = make_transformer_and_model_obesity()
    data_ingestion.main()
    logger.info(f">>>>>>>>>>stage {STAGE_NAME} completed<<<<<<<<<<<<<<<<<<<<<<<<<<")
except Exception as e:
    raise CustomException(e , sys) # type: ignore



