import csv
from file_handler import read_csv_file, read_dtype
class Dataframe:
    def __init__(self, data:dict, dtype:dict):
        self.data = data
        self.dtype = dtype
    
    #TODO: define read_csv(data_path, dtype_path)
    @classmethod
    def read_csv(cls, data_path, dtype_path):
        data = read_csv_file(data_path)
        dtype = read_dtype(dtype_path)
        return cls(data, dtype)

    #TODO: define count_nulls()
    
    #TODO: define describe()
        
    #TODO: define fillna()   
        
    #TODO: define to_csv()
                       
    
    
    
    
