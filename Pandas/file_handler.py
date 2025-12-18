import csv
def read_csv_file(file_path, dtypes:dict):
    """
    Read a CSV file and convert each column to the specified data type.

    Args:
        file_path (str): Path to the CSV data file.
        dtypes (dict): Dictionary mapping column names to data types ('int', 'float', 'string').

    Returns:
        dict: A dictionary where keys are column names and values are lists of column values.
              Missing values (empty strings) are replaced with None.
    
    """
    Data = {}
    with open(file_path, mode ='r') as file:
        csvFile = csv.reader(file)
        headers = next(csvFile)
        cnt = 0
        for header in headers:
            Data[header] = []
        for data in csvFile:
            for i, val in enumerate(data, start=0):
                if val == "":
                    Data[headers[i]].append(None)
                else:
                    try:
                        if dtypes[headers[i]] == 'int':
                            Data[headers[i]].append(int(val))
                            # print("Found int: ", val )
                        elif dtypes[headers[i]] == 'float':
                            # print("Found float: ", val )
                            Data[headers[i]].append(float(val))
                        elif dtypes[headers[i]] == 'string':
                            # print("Found str: ", val, " in the header" + headers[i] )
                            Data[headers[i]].append(str(val))
                    except ValueError as e:
                        raise ValueError(f"Cannot convert value '{val}' to type '{dtypes[headers[i]]}' for column '{headers[i]}' at row {cnt + 1}. Error: {e}")
                    except TypeError as e:
                        raise TypeError(f"Type error while converting value '{val}' for column '{headers[i]}' at row {cnt + 1}. Error: {e}")      
            # print("\n")
        # print(Data)
    return Data

def read_dtype(file_path):
    """
    Read a CSV file containing column names and their data types.

    Args:
        file_path (str): Path to the CSV file containing column names and types.

    Returns:
        dict: A dictionary where keys are column names and values are data types ('int', 'float', 'string').

    """
    dictTypes = {}
    with open(file_path, mode ='r') as file:
        dtypes = csv.DictReader(file)
        for lines in dtypes:
            dictTypes[lines['column']] = lines['dtype']

    return dictTypes
            
def write_file(file_path, data:dict):
    """
    Write a data dictionary to a CSV file.

    Args:
        file_path (str): Path to the output CSV file.
        data (dict): Dictionary where keys are column names and values are lists of column values.

    Returns:
        None
    """
    headers = list(data.keys())
    num_rows = len(next(iter(data.values())))

    with open(file_path , 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        for i in range(num_rows):
            row = [data[header][i] for header in headers]
            writer.writerow(row)

        