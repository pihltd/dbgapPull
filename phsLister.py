from cdapython import *

print(tables())

print(columns(table='project'))

id_df = column_values(column='project_id')
#phslist = []
with open('phslist.txt', "w") as f:
    for index, row in id_df.iterrows():
        if 'phs' in row['project_id']:
            #phslist.append(row['project_id'].split(".")[-1])
            f.write(row['project_id'].split(".")[-1]+"\n")
