from dataframe import Dataframe
def main():
    # TODO: Read data
    df = Dataframe.read_csv('data/titanic.csv', 'data/titanic_dtype.csv')
    print("Data: \n", df.data)
    # dictvals = read_dtype('data/titanic_dtype.csv')
    # # print(dictvals)
    # Data = read_csv_file('data/titanic.csv', dictvals)
    # # print(Data)

    # write_file('data/test.csv', Data)
    # print(count_nulls(Data))


    # TODO: Fill missing values
    # Numeric columns → mean
    # Categorical columns → mode
    df.fillna('mean', 'mode')
    df.to_csv('data/output.csv')
    print(df.count_nulls())



    # TODO:Generate statistics file


    # TODO:Write cleaned data to CSV
    pass


if __name__ == "__main__":
    main()
