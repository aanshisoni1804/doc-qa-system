# logger.py
import logging

# Logger setup
logger = logging.getLogger("DocQALogger")
logger.setLevel(logging.DEBUG)

# File handler
file_handler = logging.FileHandler("docqa.log")
file_handler.setLevel(logging.DEBUG)

# Formatter
formatter = logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s")
file_handler.setFormatter(formatter)

# Add handler to logger
logger.addHandler(file_handler)
