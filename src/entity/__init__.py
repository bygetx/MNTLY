from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Transform_Model_ObesityConfig:
    transformer_path : Path
    model_path: Path
    data_path : Path
    lgb_train_params : dict
    transformation_params : dict

