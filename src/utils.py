import os
import sys
import dill

from src.exception import CustomException


### save the preprocessor object as a pickle file using dill library.
# dill is a serialization library that allows you to save Python objects to a file and load them back later.
## This is to ensure that the same preprocessing steps can be applied to new data in the future, 
# maintaining consistency in the data transformation process.
# First: we get the directory name from the file path using os.path.dirname(file_path).
# Then we create the directory using os.makedirs() function with exist_ok=True to avoid raising an error if the directory already exists.
# Finally, we open the file in binary write mode ("wb") and use dill.dump() to serialize the object and save it to the file.
def save_object(file_path, object):
    try:
        dir_name = os.path.dirname(file_path)
        os.makedirs(dir_name, exist_ok=True)

        with open(file=file_path, mode="wb") as obj_file:
            dill.dump(obj=object, file=obj_file)

    except Exception as e:
        raise CustomException(e, sys)