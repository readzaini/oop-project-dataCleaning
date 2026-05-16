
from filemanager import FileManager
from validate import validate
from datamanager import DataManager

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
                
                # read data
                data = inst_filepath.open()
                
                #options
                options = [
                    '1. Check Data Description',
                    '2. Check null values',
                    '3. Check duplicate records',
                    '4. Remove duplicate records'
                ]
                while True:
                    print('\n Options')
                    print('\n'.join(options))
                    user_option = int(input('Choose your options: '))
                    choose_option = validate(user_option,options)
                    if not choose_option:
                        continue
                    inst_dat = DataManager(inst_filepath)
                    if choose_option == 1:
                        print(inst_dat.check_describe())
                    elif choose_option == 2:
                        print(inst_dat.check_null())
                    elif choose_option == 3:
                        num_unique,result_dupi = inst_dat.check_duplicate()

                        print(f"\n num unique record : {num_unique}")
                        print(result_dupi)
                    elif choose_option == 4:
                        transform_dat = inst_dat.remove_duplicate()
                        print('\nsuccessfully remove duplicate data')
                        while True:
                            is_download = input('download the data (yes/no): ')
                            if is_download not in ['yes','no']:
                                print('invalid input')
                                continue
                            
                            if is_download == 'no':
                                break
                            
                            success_download = inst_filepath.save()
                            if not success_download:
                                continue

                            print('\n successfully download data')    
                            exit()
                               
                    while True:
                        quit = input('\n quit (yes/no): ')
                        if quit not in ['yes','no']:
                            print('invalid input quit')
                            continue
                        if quit == 'yes':
                            exit()
                        elif quit =='no':
                            break   
                    
            except ValueError:
                print('format is wrong')

                


