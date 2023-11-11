from src.constants import *
from src.extra_files.utils import create_directories
from src.entity import (Transform_Model_ObesityConfig)
class ConfigurationManager:
    def __init__(self , transformer_path = TRANSFORMER_PATH , model_path= MODEL_PATH , data_path = DATA_PATH , lgb_train_params = LGB_TRAIN_PARAMS , transformation_params = TRANSFORMATION_PARAMS ):
        self.transformer_path = transformer_path
        self.model_path = model_path
        self.data_path = data_path
        self.lgb_train_params = lgb_train_params
        self.transformation_params = transformation_params
        dir,_ = os.path.split(self.transformer_path)
        create_directories([dir])

    def get_Transform_Model_ObesityConfig(self)-> Transform_Model_ObesityConfig:
        transform_model_obesity_config = Transform_Model_ObesityConfig( model_path=self.model_path ,
                                                                       transformer_path = self.transformer_path ,                                                                      
                                                                        data_path= self.data_path ,
                                                                        lgb_train_params = self.lgb_train_params,
                                                                        transformation_params =self.transformation_params)
        return transform_model_obesity_config
    