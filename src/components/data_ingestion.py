import os
import sys

from src.exception import CustomException
from src.logger import logging
from src.components.data_transformation import DataTransformationConfig, DataTrasnformation

import pandas as pd

from sklearn.model_selection import train_test_split
from dataclasses import dataclass


# The code defines a data ingestion component for a machine learning project. 
# It includes a configuration class `DataIngestionConfig` that specifies file paths for training, testing, and raw data.
# The @dataclass decorator in your script is used to make the DataIngestionConfig class easier to define and work with. 
# It automatically generates some special methods for the class, especially the __init__() constructor.
''' 
### Manually defining the DataIngestionConfig class without using @dataclass decorator

class DataIngestionConfig:
    def __init__(self):
        self.train_data_path = os.path.join("artifacts", "train.csv")
        self.test_data_path = os.path.join("artifacts", "test.csv")
        self.raw_data_path = os.path.join("artifacts", "data.csv")
'''
@dataclass
class DataIngestionConfig:
    train_data_path:str = os.path.join("artifacts", "train.csv")
    test_data_path:str = os.path.join("artifacts", "test.csv")
    raw_data_path:str = os.path.join("artifacts", "data.csv")

# The `DataIngestion` class contains a method `initiate_data_ingestion` that reads a CSV file into a pandas DataFrame, creates the necessary directories if they don't exist, 
# and saves the DataFrame as a CSV file in the specified path. It also includes error handling using a custom exception class `CustomException`.
class DataIngestion:
    def __init__(self):
        self.ingestion_config = DataIngestionConfig()

    def initiate_data_ingestion(self):
        logging.info(msg="Initiate data ingestion component")

        try:
            # read the data from the source file and load it as pandas dataframe
            df = pd.read_csv("C:\\Users\\oraio\\#AI-ML\\projects\\MLOps\\Student-Performance-Indicator\\study+case\\data\\stud.csv")
            logging.info(msg="data read as pandas dataframe")

            # this is to create the directory "artifacts" if it does not exist.
            # First we will get the directory name from the path, which is "artifacts" and then we will create the directory using os.makedirs() function.
            os.makedirs(os.path.dirname(self.ingestion_config.raw_data_path), exist_ok=True)

            # save the data as csv file in the artifacts folder
            df.to_csv(path_or_buf=self.ingestion_config.raw_data_path, index=False, header=True)

            # split the data into train and test set using train_test_split() function from sklearn.model_selection module.
            logging.info(msg="train test split initiated")
            train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)
            train_set.to_csv(path_or_buf=self.ingestion_config.train_data_path, index=False, header=True)
            test_set.to_csv(path_or_buf=self.ingestion_config.test_data_path, index=False, header=True)
            logging.info(msg="train test split completed")
            logging.info(msg="data ingestion completed")

            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path
            )

        # In case of an exception, we pass the following parameters to the CustomException class:
        # 1. e: the exception object that was raised during the execution of the try block
        # 2. sys: the system module for obtaining traceback information
        except Exception as e:
            raise CustomException(e, sys)



# This is for testing the data ingestion component. 
# It creates an instance of the `DataIngestion` class and calls the `initiate_data_ingestion` method to perform the data ingestion process.
if __name__ == "__main__":
    dataIngestion_obj = DataIngestion()
    dataIngestion_obj.initiate_data_ingestion()

    DataTrasnformation_obj = DataTrasnformation()
    DataTrasnformation_obj.initiate_data_transformation(
        train_path=dataIngestion_obj.ingestion_config.train_data_path,
        test_path=dataIngestion_obj.ingestion_config.test_data_path)