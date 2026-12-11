import pandas as pd
import numpy as np
import os
import openpyxl

conversion_sheet = (('AtomN', 'Elem', 'Oxide', 'AtomMass', 'MolecMass', 'ElemToOx', 'OxToElem'), (1, 'H', 'H2O', 1.00794, 9.00744, 8.936484315, 0.111900829), (3, 'Li', 'Li2O', 6.941, 14.9405, 2.15249964, 0.464576152), (4, 'Be', 'BeO', 9.012182, 25.011182, 2.775263749, 0.360326113), (5, 'B', 'B2O3', 10.811, 34.8095, 3.219822403, 0.310576136), (6, 'C', 'CO2', 12.0107, 44.0087, 3.664124489, 0.272916492), (11, 'Na', 'Na2O', 22.98976928, 30.98926928, 1.347959125, 0.741862258), (12, 'Mg', 'MgO', 24.305, 40.304, 1.658259617, 0.603041882), (13, 'Al', 'Al2O3', 26.9815386, 50.9800386, 1.889441494, 0.529256928), (14, 'Si', 'SiO2', 28.0855, 60.0835, 2.13930676, 0.467441144), (15, 'P', 'P2O5', 30.973762, 70.971262, 2.291334905, 0.436426817), (16, 'S', 'SO3', 32.065, 80.062, 2.496865741, 0.400502111), (19, 'K', 'K2O', 39.0983, 47.0978, 1.204599688, 0.830151302), (20, 'Ca', 'CaO', 40.078, 56.077, 1.399196567, 0.714695865), (21, 'Sc', 'Sc2O3', 44.955912, 68.954412, 1.533823004, 0.651965707), (22, 'Ti', 'TiO2', 47.867, 79.865, 1.668477239, 0.599348901), (23, 'V', 'V2O5', 50.9415, 90.939, 1.785165337, 0.560172203), (24, 'Cr', 'Cr2O5', 51.9961, 91.9936, 1.769240385, 0.565214319), (24, 'Cr', 'Cr2O3', 51.9961, 75.9946, 1.461544231, 0.684207825), (25, 'Mn', 'MnO', 54.938045, 70.937045, 1.291218954, 0.77446199), (25, 'Mn', 'MnO2', 54.938045, 86.936045, 1.582437908, 0.631936327), (25, 'Mn', 'Mn2O3', 54.938045, 78.936545, 1.436828431, 0.69597732), (26, 'Fe', 'Fe2O3', 55.845, 79.8435, 1.429734085, 0.699430761), (26, 'Fe', 'FeO', 55.845, 71.844, 1.28648939, 0.77730917), (27, 'Co', 'Co2O3', 58.933195, 82.931695, 1.407215322, 0.710623303), (27, 'Co', 'Co3O4', 58.933195, 80.265195, 1.361969175, 0.734231008), (27, 'Co', 'CoO', 58.933195, 74.932195, 1.271476882, 0.78648697), (28, 'Ni', 'NiO', 58.6934, 74.6924, 1.272586015, 0.785801501), (29, 'Cu', 'CuO', 63.546, 79.545, 1.251770371, 0.798868565), (30, 'Zn', 'ZnO', 65.409, 81.408, 1.244599367, 0.803471403), (31, 'Ga', 'Ga2O3', 69.723, 93.7215, 1.344197754, 0.743938157), (32, 'Ge', 'GeO2', 72.64, 104.638, 1.440501101, 0.694202871), (33, 'As', 'As2O3', 74.9216, 98.9201, 1.320314836, 0.75739511), (34, 'Se', 'SeO2', 78.96, 110.958, 1.405243161, 0.711620613), (37, 'Rb', 'Rb2O', 85.4678, 93.4673, 1.093596653, 0.914413918), (38, 'Sr', 'SrO', 87.62, 103.619, 1.182595298, 0.845597815), (39, 'Y', 'Y2O3', 88.90585, 112.90435, 1.269931619, 0.787443974), (40, 'Zr', 'ZrO2', 91.224, 123.222, 1.350762957, 0.740322345), (41, 'Nb', 'Nb2O5', 92.90638, 132.90388, 1.430514029, 0.699049418), (42, 'Mo', 'MoO3', 95.94, 143.937, 1.500281426, 0.666541612), (44, 'Ru', 'RuO4', 101.07, 165.066, 1.633184921, 0.612300534), (46, 'Pd', 'PdO', 106.42, 122.419, 1.150338282, 0.869309503), (47, 'Ag', 'Ag2O', 107.8682, 115.8677, 1.074159947, 0.930960052), (48, 'Cd', 'CdO', 112.411, 128.41, 1.142325929, 0.8754069), (49, 'In', 'In2O3', 114.818, 138.8165, 1.209013395, 0.827120695), (50, 'Sn', 'SnO2', 118.71, 150.708, 1.269547637, 0.78768214), (51, 'Sb', 'Sb2O5', 121.76, 161.7575, 1.32849458, 0.752731713), (52, 'Te', 'TeO2', 127.6, 159.598, 1.250768025, 0.799508766), (55, 'Cs', 'Cs2O', 132.9054519, 140.9049519, 1.060189404, 0.943227687), (56, 'Ba', 'BaO', 137.327, 153.326, 1.116502946, 0.895653705), (57, 'La', 'La2O3', 138.90547, 162.90397, 1.172768574, 0.852683148), (58, 'Ce', 'CeO2', 140.116, 172.114, 1.228367924, 0.814088337), (58, 'Ce', 'CeO', 140.116, 156.115, 1.114183962, 0.897517855), (58, 'Ce', 'Ce2O3', 140.116, 164.1145, 1.171275943, 0.853769777), (59, 'Pr', 'Pr6O11', 140.90765, 170.23915, 1.208161161, 0.827704144), (60, 'Nd', 'Nd2O3', 144.242, 168.2405, 1.166376645, 0.857355987), (62, 'Sm', 'Sm2O3', 150.36, 174.3585, 1.159606943, 0.86236117), (63, 'Eu', 'EU2O3', 151.964, 175.9625, 1.157922271, 0.863615827), (64, 'Gd', 'Gd2O3', 157.25, 181.2485, 1.152613672, 0.867593387), (65, 'Tb', 'Tb4O7', 158.92535, 186.9236, 1.176172335, 0.850215543), (66, 'Dy', 'Dy2O3', 162.5, 186.4985, 1.147683077, 0.871320681), (67, 'Ho', 'Ho2O3', 164.93032, 188.92882, 1.145506903, 0.872975971), (68, 'Er', 'Er2O3', 167.259, 191.2575, 1.143481068, 0.874522568), (69, 'Tm', 'Tm2O3', 168.93421, 192.93271, 1.14205826, 0.875612072), (70, 'Yb', 'Yb2O3', 173.04, 197.0385, 1.138687587, 0.878204006), (71, 'Lu', 'Lu2O3', 174.967, 198.9655, 1.13716015, 0.879383612), (72, 'Hf', 'HfO2', 178.49, 210.488, 1.179270547, 0.847981833), (73, 'Ta', 'Ta2O5', 180.94788, 220.94538, 1.221044314, 0.818971096), (74, 'W', 'WO3', 183.84, 231.837, 1.261080287, 0.792970924), (75, 'Re', 'Re2O7', 186.207, 242.2035, 1.300721777, 0.768803919), (76, 'Os', 'OsO4', 190.23, 254.226, 1.336413815, 0.748271223), (77, 'Ir', 'IrO2', 192.217, 224.215, 1.166468106, 0.857288763), (78, 'Pt', 'PtO2', 195.084, 227.082, 1.164021652, 0.859090549), (80, 'Hg', 'HgO', 200.59, 216.589, 1.079759709, 0.926131983), (81, 'Tl', 'Tl2O3', 204.3833, 228.3818, 1.117419085, 0.894919385), (82, 'Pb', 'PbO', 207.2, 223.199, 1.077215251, 0.928319571), (83, 'Bi', 'Bi2O3', 208.9804, 232.9789, 1.114836128, 0.896992818), (90, 'Th', 'ThO2', 232.03806, 264.03606, 1.137899791, 0.878812008), (92, 'U', 'U3O8', 238.02891, 280.69291, 1.179238732, 0.848004711), (92, 'U', 'UO3', 238.02891, 286.02591, 1.201643573, 0.832193524), (92, 'U', 'UO2', 238.02891, 270.02691, 1.134429049, 0.881500699))
conversion_sheet = pd.DataFrame(conversion_sheet[1:], columns=conversion_sheet[0])

pwd = %pwd
conversion_sheet = pd.read_csv(f'{pwd}\data\conversion_sheet.csv', delimiter = ';', header = 0)


def import_data(path = None):
    '''returns a dataFrame, store in a variable
    path: the directory where the file is, the function returns the files within the paste'''
    
    pwd = %pwd # print working directory

    if path == None:
        path = input(f'{pwd}\:')
        path = f'{pwd}\{path}'
    print('\nFILES:')
    display(os.listdir(f'{path}'))
    print()
    fileName = input('file name: ') 
    xls = pd.ExcelFile(f'{path}/{fileName}') # stores excel file
    print('\nSHEETS: ')
    display(xls.sheet_names) # list sheets
    print()
    sheet = input('load sheet: ') # select sheet
    database = pd.read_excel(f'{path}/{fileName}', sheet_name = sheet) # get data
    print()
    print(f'Data sample:\n{database.head()}') # display sample of data

    print(f'\nfile path = {path}/{fileName}', sep = '')

    print('\nImport successful!')
    return database # to store in a var

def import_data_drive():
  from googleapiclient.http import MediaFileUpload
  from google.colab import drive
  from google.colab import files
  ''' when working on Colab ...
  returns a dataFrame, store in a variable'''
  path = 'drive/MyDrive/' + input('drive/MyDrive/...')
  print('\nFILES:')
  display(os.listdir(f'{path}'))
  print()
  fileName = input('file name: ') 
  xls = pd.ExcelFile(f'{path}/{fileName}') # stores excel file
  print('\nSHEETS: ')
  display(xls.sheet_names) # list sheets
  print()
  sheet = input('load sheet: ') # select sheet
  database = pd.read_excel(f'{path}/{fileName}', sheet_name = sheet) # get data
  print()
  print(f'Data sample:\n{database.head()}') # display sample of data

  print(f'\nfile path = {path}/{fileName}', sep = '')

  print('\nImport successful!')
  return database # to store in a var

def remove_chars(main_df):
  for i in range(0,5):
    for i, v in enumerate(main_df.columns):
      string = str(v)
      main_df.rename(columns = {v:string.lower()}, inplace = True)

    for i, v in enumerate(main_df.columns): #por algum motivo se vc fizer rename no mesmo 'for' nao funciona
      string = str(v)
      main_df.rename(columns = {v:string.strip()}, inplace = True)

    for i, v in enumerate(main_df.columns):
      string = str(v)
      main_df.rename(columns = {v:string.strip('%')}, inplace = True)

    for i, v in enumerate(main_df.columns):
      string = str(v)
      main_df.rename(columns = {v:string.strip('_')}, inplace = True)
  print(f'Check headers conversion: \n \n {main_df.columns}')
  return main_df

def elem_to_oxide(main_df, conversion_df):
  """Converts dataframe's header and values using a conversion sheet as criteria."""
  new_df = main_df.copy() # new dataframe to delete data before the remove_chars() to maintain uppercases etc

  ## clean headers ##
  main_df = remove_chars(main_df) # check headers ...

  ##################################
  
  ## creating new empty dataframe ##
  breakFlag = False
  for i, v in enumerate(main_df.columns): 
    for j in conversion_df['Elem']:
      # print(f'{v} == {j.lower()} = {v == j.lower()}')
      if v == j.lower():                                # testing if the column name matches any elements
        to_delete = new_df.iloc[:, i:].columns.tolist() # setting list of columns to delete, based on first 
        new_df.drop(columns= to_delete, inplace=True)   # element column index [ i:]; dropping columns.
        breakFlag = True # --> all this bullshit is to speed the code, skipping both loops
        break            # otherwise the loop would keep testing if the column in main_df exists
    if breakFlag == True:
      break
    
  ## converting data to new dataframe ##      
  for i in main_df.columns:                             #same loop than before
    if main_df.loc[:, i].all() != 'NaN' or '' or 0. or None: # skip no data columns 
      for j, k, m in zip(conversion_df['Elem'], conversion_df['Oxide'], conversion_df['ElemToOx']): #DataFrame with headers now
        if i == j.lower():   # test if elem matches main_df columns, if True append new pd.Series to the new_df
                             # the thing if when you define a column that doesnt exist, it creates another one, it works like an append
          new_df[f'{k}'] = pd.Series(dtype = 'float16') # saying to new_df to set a new pd.Series named after the Oxide column (k), 
                                                        # so it creates a new empty one 
                                                        # dtype: defining the dtype to skip an output warning
          new_df.loc[:, k] = main_df.loc[:, i] * m      # finally taking the main_df value, multiplying by the 
                                                        # ElemToOx factor and putting to the values of the new column

  return new_df

def oxide_to_elem(main_df, conversion_df):
  """Converts dataframe's header and values using a conversion sheet as criteria."""
  new_df = main_df.copy() # new dataframe to delete data before the remove_chars() to maintain uppercases etc

  ## clean headers ##
  main_df = remove_chars(main_df) # check headers ...

  ##################################
  
  ## creating new empty dataframe ##
  breakFlag = False
  for i, v in enumerate(main_df.columns): 
    for j in conversion_df['Oxide']:
      # print(f'{v} == {j.lower()} = {v == j.lower()}')
      if v == j.lower():                                # testing if the column name matches any elements
        to_delete = new_df.iloc[:, i:].columns.tolist() # setting list of columns to delete, based on first 
        new_df.drop(columns= to_delete, inplace=True)   # element column index [ i:]; dropping columns.
        breakFlag = True # --> all this bullshit is to speed the code, skipping both loops
        break            # otherwise the loop would keep testing if the column in main_df exists
    if breakFlag == True:
      break
    
  ## converting data to new dataframe ##      
  for i in main_df.columns:                             #same loop than before
    if main_df.loc[:, i].all() != 'NaN' or '' or 0. or None: # skip no data columns 
      for j, k, m in zip(conversion_df['Oxide'], conversion_df['Elem'], conversion_df['OxToElem']): #DataFrame with headers now
        if i.lower() == j.lower():   # test if elem matches main_df columns, if True append new pd.Series to the new_df
                             # the thing if when you define a column that doesnt exist, it creates another one, it works like an append
          new_df[f'{k}'] = pd.Series(dtype = 'float16') # saying to new_df to set a new pd.Series named after the Oxide column (k), 
                                                        # so it creates a new empty one 
                                                        # dtype: defining the dtype to skip an output warning
          new_df.loc[:, k] = main_df.loc[:, i] * m      # finally taking the main_df value, multiplying by the 
                                                        # ElemToOx factor and putting to the values of the new column

  return new_df

def elem_to_oxide_array(main_df, conversion_df):
  """Converts dataframe's header and values using a conversion sheet as criteria."""
  headers = list(main_df.columns)
  main_df = np.array(main_df)
  new_df = main_df.copy()
  conversion_df = np.array(conversion_df.copy())
  
  ## clean headers ##
  for t in range(0,5):
    for i, v in enumerate(headers):
      string = str(v)
      headers[i] = headers[i].lower()

    for i, v in enumerate(headers):
      string = str(v)
      headers[i] = headers[i].strip()

    for i, v in enumerate(headers):
      string = str(v)
      headers[i] = headers[i].strip('%')

    for i, v in enumerate(headers):
      string = str(v)
      headers[i] = headers[i].strip('_')

  print(f'Check headers conversion: \n \n {headers}')
  
  ##################################
  
  ## creating new empty array ##
  breakFlag = False
  for i, v in enumerate(headers):
    for j in conversion_df[:,1]:
      # print(f'{v} == {j.lower()} = {v == j.lower()}')
      if v == j.lower():
        new_headers = np.array(headers)
        new_df = np.delete(new_df, np.s_[i:], axis=1)
        new_headers = np.delete(new_headers, np.s_[i:])
        breakFlag = True # all this bullshit is to speed the code, skipping both loops
        break
    if breakFlag == True:
      break
  
  ## converting data to new dataframe ##      
  for i, v in enumerate(headers):  
    for j, k, m in zip(conversion_df[:,1], conversion_df[:,2], conversion_df[:,5]):
      if v == j.lower():
        new_headers = np.append(new_headers, k)

        new_df = np.append(new_df, (np.array([main_df[:,i]*m])).transpose(), axis=1)
        
  ## array to DataFrame ##
  new_df = pd.DataFrame(new_df, columns=new_headers)

  return new_df


def df_to_excel(path, new_df, shname='new sheet', mode = 'a'): 
  ''' writes the converted dataframe to a new excel sheet of a especified file or a new file
      It takes some minutes depending on the size of data, and the computer.

    mode : 'a' append a new sheet to an existing file 
           'w' creates a new file (overwrites if the file exists) on the path with the given new name 
   '''
  with pd.ExcelWriter(path = path, mode=mode, engine="openpyxl") as writer:
      new_df.to_excel(writer,sheet_name=f'{shname}')
      writer.save()

def oxide_to_mol(main_df, conversion_df, O, justAPFU=True):
    '''
    O : the basis amount of Oxigens of the mineral formula
    justAPFU : if True, it returns just a converted DataFrame
               if False, it returns cation_proportion, equivalent_charge, Oxigen%_factor, converted APFU 
    '''
    new_df = main_df.copy()
    remove_chars(main_df)

    ## creating new empty dataframe ##
    breakFlag = False
    for i, v in enumerate(main_df.columns): 
        for j in conversion_df['Oxide']:
            if v == j.lower():
                index_first_elem = i
                to_delete = new_df.iloc[:, i:].columns.tolist()
                new_df.drop(columns= to_delete, inplace=True)
                breakFlag = True
                break
            if breakFlag == True:
                break
    
    eq_charge = new_df.copy()

    for i in main_df.columns:                             
        if main_df.loc[:, i].all() != 'NaN' or '' or 0.0 or None:
            for e, j, k, m, n in zip(conversion_df['Elem'], conversion_df['Oxide'], conversion_df['Cations'], 
                                        conversion_df['MolecMass'], conversion_df['Valency']):
                if i.lower() == j.lower():
                    new_df[f'{e}'] = pd.Series(dtype = 'float16')
                    new_df.loc[:, f'{e}'] = (main_df.loc[:, i] / m) * k # cation proportion

                    eq_charge[f'{e}'] = pd.Series(dtype = 'float16')
                    eq_charge.loc[:, f'{e}'] = new_df.loc[:, f'{e}'] * n  # equivalent charge
    
    cation_proportion = new_df.copy()

    Opct = pd.Series(index = range(0,len(new_df)),dtype='float16')
    for x in new_df.index:
        total = sum(eq_charge.iloc[x, index_first_elem:])
        Opct.iloc[x] = (O*2) / total

    for i in new_df.columns[index_first_elem:]:
        new_df[f'{i}'] = new_df[f'{i}'] * Opct # Atoms per Formula unit (APFU)
    
    if justAPFU==True:
        return new_df
    else:
        return cation_proportion, eq_charge, Opct, new_df    

chromite = import_data()

chromite = elem_to_oxide(chromite, conversion_sheet)
chromite

chromite_oxide = import_data()
chromite_oxide.drop(columns=['cr2o5', 'fe2o3', 'mn2o3', 'mno2'], inplace=True)

cation_proportion, eq_charge, Opct, chromite_mol = oxide_to_mol(chromite_oxide,conversion_sheet, O = 4, justAPFU=False)
# print(cation_proportion)
# print(eq_charge)
# print(Opct)
print(chromite_mol[0:3])
df_to_excel('c:\\Repositories\\element_oxide\\data\\Analises_MEV-EDS_Vivian.xlsx', chromite_mol, shname='chromite_mol')
DF = import_data()

DFcopy = DF.copy()
array_method = elem_to_oxide_array(DFcopy, conversion_sheet)
print(array_method.shape)

DFcopy = DF.copy()
dataframe_method = elem_to_oxide(DFcopy, conversion_sheet)
print(dataframe_method.shape)
#display(dataframe_method)
path = 'drive/MyDrive/Colab Notebooks - Matheus/Data/database_sf_2022_05_py.xlsx'
df_to_excel(path, array_method, shname = 'array_method')
df_to_excel(path, dataframe_method, shname = 'dataframe_method')

df_to_excel(path, conversion_sheet, shname = 'conversion_table')

chlorite_test = import_data()

display(chlorite_test.head())

chlorite_test = oxide_to_elem(chlorite_test, conversion_sheet)
display(chlorite_test.head())

chlorite_test = elem_to_oxide(chlorite_test,conversion_sheet)
display(chlorite_test)

chlorite_test.drop(columns= ['Cr2O5', 'Fe2O3', 'Co2O3', 'Co3O4', 'Mn2O3', 'MnO2'], axis=1, inplace=True)
display(chlorite_test)
chlorite_mol = chlorite_test[chlorite_test['Mineral'] == 'chlorite'].copy()

chlorite_mol = oxide_to_mol(chlorite_mol, conversion_sheet,O = 14)
display(chlorite_mol)

chlorite_test[chlorite_test['Mineral'] == 'serpentine'] 

serpentine_mol = chlorite_test[chlorite_test['Mineral'] == 'serpentine'].copy()
serpentine_mol.reset_index(inplace=True)
display(serpentine_mol)

serpentine_mol = oxide_to_mol(serpentine_mol, conversion_sheet, O = 7)
display(x)
df_to_excel('c:\\Repositories\\element_oxide\\data\\oxide_to_mol_model.xlsx', serpentine_mol, shname= 'serpentine_converted2', mode='a')

os.listdir('data')


data = pd.read_csv('data/ICP-OES_PINiCo2.csv', header=0)
data


icp_ox = elem_to_oxide(data, conversion_sheet)


df_to_excel('c:/Repositories/element_oxide/data/ICP_Oxide.xlsx', icp_ox, mode='w')


chromite = pd.read_csv('C:\Repositories\Mineralogic_Exp_Data\chromite_500x350_pxdata.csv')
chr_ox = elem_to_oxide(chromite, conversion_sheet)


chr_ox.drop(columns = ['Unnamed: 0', 'Counts Per Second','Grey Level', 'CO2', 
            'Fe2O3', 'Cr2O5','V2O5', 'SO3', 'Na2O','MnO2', 'Mn2O3','Co2O3',
            'Co3O4', 'ZnO', 'Sc2O3', 'K2O'], axis= 1, inplace=True)


chr_ion = oxide_to_mol(chr_ox, conversion_sheet, O = 4, )
chr_ion.to_csv('C:\Repositories\Mineralogic_Exp_Data\chromite_500x350_APFU.csv')



elem_to_oxide()
oxide_to_mol()  


