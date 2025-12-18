import csv
from .file_handler import read_csv_file, read_dtype, write_file
from . import stats

class Dataframe:
    def __init__(self, data:dict, dtype:dict):
        self.data = data
        self.dtype = dtype
    
    #TODO: define read_csv(data_path, dtype_path)
    @classmethod
    def read_csv(cls, data_path, dtype_path):
        dtypes = read_dtype(dtype_path)
        data = read_csv_file(data_path, dtypes)
        return cls(data, dtypes)

    #TODO: define count_nulls() # without using bulit-in python functions
    def count_nulls(self):
        dictNulls = {}
        for col in self.data:
            if col not in dictNulls:
                dictNulls[col] = 0
            for val in self.data[col]:
                if val == None:
                    dictNulls[col]+=1
        return dictNulls
    
    #TODO: define describe()
    def describe(self):
        headerRow = ['column', 'nulls', 'max', 'min', 'mean', 'median', 'mode']
        with open('data/describe.csv', 'w') as file:
            writer = csv.writer(file)
            writer.writerow(headerRow)
            for col in self.data:
                nulls = self.count_nulls()[col]
                if self.dtype[col] in ['int', 'float']:
                    maxVal = stats.get_col_max(self.data[col])
                    minVal = stats.get_col_min(self.data[col])
                    meanVal = stats.get_col_mean(self.data[col])
                    medianVal = stats.get_col_median(self.data[col])
                    modeVal = stats.get_col_mode(self.data[col])
                else:
                    maxVal = 'N/A'
                    minVal = 'N/A'
                    meanVal = 'N/A'
                    medianVal = 'N/A'
                    modeVal = stats.get_col_mode(self.data[col])
                
                row = [col, nulls, maxVal, minVal, meanVal, medianVal, modeVal]
                writer.writerow(row)
        pass
        
    #TODO: define fillna()   
    def fillna(self, num_strategy, cat_strategy):
        for col in self.data:
            if self.dtype[col] in ['int', 'float']:
                if num_strategy == 'mean':
                    num_strategyFunction = stats.get_col_mean
                elif num_strategy == 'median':
                    num_strategyFunction = stats.get_col_median
                else:
                    raise ValueError(f"Invalid numeric strategy: {num_strategy}. Use 'mean' or 'median'.")

                fillValue = num_strategyFunction(self.data[col])
            else:
                if cat_strategy == 'mode':
                    cat_strategyFunction = stats.get_col_mode
                else:
                    raise ValueError(f"Invalid categorical strategy: {cat_strategy}. Use 'mode'.")
                fillValue = cat_strategyFunction(self.data[col])

            
            for i in range(len(self.data[col])):
                if self.data[col][i] == None:
                    self.data[col][i] = fillValue
      

        
    #TODO: define to_csv()
    def to_csv(self, file_path):
        write_file(file_path, self.data)                       
    
    
    
    
