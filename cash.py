import pandas as pd

def main():

    class Cash:

        def __init__(self, file_path):
            self.df = pd.read_csv(file_path)

        def __pos__(self): 
            first_len = len(self.df)
            self.df.drop_duplicates(inplace=True) #удаляю повт строки
            print(f"Удалено количество повторяющих строк в наборе данных: {first_len - len(self.df)}")
            return self

        def razb_save(self, column_name):
            df_0 = self.df[self.df[column_name] >0]
            df_no_0 = self.df[self.df[column_name]==0.0]


            df_0.to_csv('cash_no_0.csv', index=False) #индекс для нумерации(чтобы не повторялась со строчной)
            df_no_0.to_csv('cash_0.csv', index=False)

    fle = Cash('var10.csv')
    fle = +fle 
    fle.razb_save('Сумма cash-back')

if __name__ == "__main__":
    main()