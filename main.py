import Pandas
import os
def main():
    os.system("clear")
    # TODO: Read data
    df = Pandas.Dataframe.read_csv('data/titanic.csv', 'data/titanic_dtype.csv')
    # print("Data: \n", df.data)

    # dictvals = read_dtype('data/titanic_dtype.csv')
    # # print(dictvals)
    # Data = read_csv_file('data/titanic.csv', dictvals)
    # # print(Data)
    # write_file('data/test.csv', Data)
    # print(count_nulls(Data))

    print("Null Count: ", df.count_nulls())
    # TODO: Fill missing values
    # Numeric columns → mean
    # Categorical columns → mode
    df.fillna('mean', 'mode')

    print("Null Count after filling N/A: ", df.count_nulls())

    # TODO:Generate statistics file
    df.describe()

    # TODO:Write cleaned data to CSV
    df.to_csv('data/output.csv')

if __name__ == "__main__":
    main()
