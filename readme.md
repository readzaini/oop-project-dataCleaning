# Make Dataset Cleaning System

https://www.kaggle.com/datasets/zeeshier/student-admission-records

## Tech Stack

In this project we will using python as programiing language and pandas (read csv file)

## Setup

- Make a project folder
- install python in local computer, add to path, and instal python (publisher microsofot) extension in vs code
- go to project directory
- open your cmd, make a virtual environment 

```cmd
python -m venv venv
```

- activate 
```cmd
vevn\Scripts\activate
```

- install pandas

```cmd
pip install pandas
```
## Make Program
### Defining Class

Using separation of rensposibilty principle (flow - action - who has the action -  grouping), we want create several classes such as
1. App classes (handles user interaction)
2. FileManager (hanfles file input and output)
3. DataManager (handle data cleaning and description)

### Make atribute and beviour for each class

#### Read format file and validate

Using instance as attribute we make filemanager.py thath consists class and behaviour to handle file input path.

```python
import os

class FileManager:
    def __init__(self,path):
        self.path = path
    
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
        return True
```

explanation:

- this class have parameter path and save the path to its instance (self.path)
- to validate the input file, we must make method validate
- using os library if filepath is not found

and then in app.py

```python
from filemanager import FileManager
class App:
    def __init__(self):
        pass
    # run method
    def run(self):
        while True:
            try:
                print('\n Welcome to our app')
                filepath = input('\n Enter your filepath: ')
                if filepath.isdigit():
                    print('The input should not number')
                    continue
                if not filepath:
                    print('The input should not be empty')
                    continue
                inst_filepath = FileManager(filepath)
                check_validate = inst_filepath.validate()
                if not check_validate:
                    continue
                
                else:
                    print('format csv')
                    break
            except:
                print('format is wrong')
```

and then  to tracking **state** / status of object, we **creating default value** to store the state of the object. So with this state, we know if the path already validate or not

```python
class FileManager:
    def __init__(self,path):
        self.path = path
        # state for objet
        self.is_validate =  False
        self.data = None
```

and change the state of object 

```python
 # change state of objeect
        self.is_validate = True
        return True
```

And then add method open in file manager

```python
   def open(self):
        if self.is_validate:
            try:
                self.data = pd.read_csv(self.path)
                return self.data
            except Exception as e:
                print(f"Error reading file:{e}")
                return None
            
        
```

the reason we use try-except is we handle error when excecute the code is suddenly failed. We expect not knowing the error will happen.

#### Add behaviour in DataManager

After we read data, we want operating cleaning process for uploaded data. So we need creating datamanager.py for handle cleaning of data. The behaviour of this class consist of:
1. Describe data
2. Check duplicate
3. Check missing value
4. Remove duplicate

```python
class DataManager:
    def __init__(self,file):
        self.file = file
```

explanation

The instance of FileManager becomes an attribute of DataManager and is stored in self.file, so DataManager can access the state and methods of the FileManager object.

##### Describe Data

```python
    
    def check_describe(self):
        if not self.file.is_validate :
            print('Validate first')
            return False
        
        return self.file.data.describe()
```

##### Check missing value

```python
 def check_null(self):
        if not self.file.is_validate :
            print('Validate first')
            return False
        
        return self.file.data.isnull().sum()
    
```

##### Check duplicated record

Because we want mapping all record that have duplicate row, we use groupby

```python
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
    
```

reason we write inside () is to applying multiline writing and groupby based all column,  and then count using .size() after we count convert to pandas dataframe using reset_index and we show only count > 1 using query method

##### Remove Duplicated

```python
 def remove_duplicate(self):
        if not self.file.is_validate :
            print('Validate first')
            return False
        result = self.file.data.drop_duplicates()
        # update state
        self.file.data = result

        return self.file.data

```

the advantage instance filemanage become attribute of datamanager is we can access attribute and method inside filemanager, for example code above we updata state self.file.data to updated data (after we remove)

#### Add Behaviour in FileManage

To handle input-output file, we make filemanager.py to handle files. The method consist of
1. read data
2. validate format data type
3. save 

```python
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
```

Explanation:
- we use tkinter libryary to open file explore and choose path directory for download data

## Final Result 

Using this dataset and download it to local computer:

https://www.kaggle.com/datasets/zeeshier/student-admission-records


![alt text](0ab080b4-65c5-4444-adab-916884b5b779.gif)


