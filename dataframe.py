import csv
class Dataframe:
    def __init__(self, data:dict, dtype:dict):
        pass
    
    #TODO: define read_csv(data_path, dtype_path)
    def read_csv(data_path, dtype):
        with open(data_path, mode ='r') as file:
            csvFile = csv.reader(file)
            for lines in csvFile:
                    print(lines)
    
    #TODO: define count_nulls()
    
    #TODO: define describe()
        
    #TODO: define fillna()   
        
    #TODO: define to_csv()
                       
    
    
    
    
