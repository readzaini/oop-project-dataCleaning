class DataManager:
    def __init__(self,file):
        self.file = file
        
    def check_describe(self):
        if not self.file.is_validate :
            print('Validate first')
            return False
        
        return self.file.data.describe()
    
    def check_null(self):
        if not self.file.is_validate :
            print('Validate first')
            return False
        
        return self.file.data.isnull().sum()
    
    def check_duplicate(self):
        if not self.file.is_validate :
            print('Validate first')
            return False
        
        # check duplicate
        # inside () chaining/multiline
        df_dupi = (self.file.data.groupby(list(self.file.data.columns))
            .size() 
            .reset_index(name='count')
            .query('count > 1')
        )

        num_unik = len(df_dupi)
        return num_unik,df_dupi
    
    def remove_duplicate(self):
        if not self.file.is_validate :
            print('Validate first')
            return False
        result = self.file.data.drop_duplicates()
        # update state
        self.file.data = result

        return self.file.data


        

            