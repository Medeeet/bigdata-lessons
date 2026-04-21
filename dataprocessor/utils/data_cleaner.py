import pandas as pd


class DataCleaner:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = self.load_data()

    def load_data(self):

        ext = self.file_path.split('.')[-1].lower()
        if ext == 'csv':
            return pd.read_csv(self.file_path)
        elif ext == 'json':
            return pd.read_json(self.file_path)
        elif ext == 'txt':
            return pd.read_csv(self.file_path, sep='\t')
        elif ext == 'xlsx':
            return pd.read_excel(self.file_path)
        else:
            raise ValueError("Қолдау көрсетілмейтін формат!")

    def get_shape(self):

        return self.df.shape

    def get_null_info(self):

        return self.df.isnull().sum()

    def get_numeric_stats(self):

        return self.df.describe()

    def get_top_values(self, column_name):

        return self.df[column_name].value_counts().head()

    def clean_data(self):


        self.df = self.df.drop_duplicates()


        for col in self.df.select_dtypes(include=['object']):
            self.df[col] = self.df[col].str.strip()


        return "Тазалау аяқталды!"

