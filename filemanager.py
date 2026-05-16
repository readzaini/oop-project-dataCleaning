import os
import pandas as pd
from tkinter import filedialog

class FileManager:
    def __init__(self,path):
        self.path = path
        # state for objet
        self.is_validate =  False
        self.data = None
    def validate(self):

        if not self.path:
            print('Path is Empty')
            return False
        elif not os.path.exists(self.path):
            print('File is not found')
            return False
        elif not self.path.endswith('.csv'):
            print('Format is wrong')
            return False
        # change state of objeect
        self.is_validate = True
        return True
    
    def open(self):
        if self.is_validate:
            try:
                self.data = pd.read_csv(self.path)
                return self.data
            except Exception as e:
                print(f"Error reading file:{e}")
                return None
    
    def save(self):
        if self.data is None:
            print('Data is not loaded')
            return False
        

        try:
            # save
            path_download = filedialog.asksaveasfilename(
                initialdir="C:/Users/user/Downloads",
                filetypes=[('CSV File','*.csv')],
                title='Save dataset',
                defaultextension='.csv'

            )
            
            if not path_download:
                print('download cancelled')
                return False
            
            self.data.to_csv(path_download,index=False)
            return True
        except Exception as e:
            print('error : {e}')
            return False

        
        
