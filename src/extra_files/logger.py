import logging
import os
import sys
from datetime import datetime

log_file = f"{datetime.now().strftime('%d_%m_%Y_%H_%M_%S')}.log"
loggign_str = "[%(asctime)s] : %(levelname)s : %(module)s :%(message)s "
log_dir = "logs"
log_file_path = os.path.join(os.getcwd(), log_dir , log_file)
os.makedirs(log_dir , exist_ok=True)

logging.basicConfig(
    filename=log_file_path,
    format=loggign_str,
    level=logging.INFO,
)

# set up logging to console
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)
# set a format which is simpler for console use
formatter = logging.Formatter(loggign_str)
console.setFormatter(formatter)
# add the handler to the root logger
logging.getLogger('').addHandler(console)


logger = logging.getLogger("textsummarizelogger")