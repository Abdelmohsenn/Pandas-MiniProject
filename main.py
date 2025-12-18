from file_handler import read_csv_file, read_dtype, write_file
import pandas as pd
def main():
    # TODO: Read data
    dictvals = read_dtype('data/titanic_dtype.csv')
    # print(dictvals)
    Data = read_csv_file('data/titanic.csv', dictvals)
    # print(Data)
    df = pd.read_csv('data/test.csv')

    # write_file('data/test.csv', Data)
    
    # TODO: Fill missing values
    # Numeric columns → mean
    # Categorical columns → mode


    # TODO:Generate statistics file


    # TODO:Write cleaned data to CSV
    pass


if __name__ == "__main__":
    main()
