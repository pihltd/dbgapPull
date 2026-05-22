import pandas as pd
pd.set_option('future.no_silent_downcasting', True)


inputfile = '/media/sf_VMShare/CRDCdbGaP/NoCRDC_Staff_Merged_Approved_Requesters.tsv.xlsx'
#inputfile = '/media/sf_VMShare/CRDCdbGaP/testStartingList.xlsx'

start_df = pd.read_excel(inputfile, sheet_name='Full_Merged_Approved_Requesters')

cleandflist = []

#Get unique last names
lastnamelist = start_df['lname'].unique().tolist()

for lastname in lastnamelist:
    lastname_df = start_df.query('lname == @lastname')
    #print(f"Lastname DF:\n{lastname_df}\n")
    
    #Get all first names for the last names
    firstnamelist = lastname_df['fname'].unique().tolist()
    #print(f"Firstnamelist: {firstnamelist}")
    for firstname in firstnamelist:
        phslist = []
        user_df = lastname_df.query('fname == @firstname')
        #print(f"UserDF:\n{user_df}\n")

        # Need to get an idea of how many phs numbers each user has
        phslist = user_df['phs'].unique().tolist()
        #print(f"PHSList{phslist}")
        #if len(phslist) > 1:
        #    print(f"PHSList: {phslist}")
        replacestring = ",".join(phslist)
        #Now de-dup based on research use statement
        single_user_deduped_df = user_df.drop_duplicates(subset=['rus'])

        #Drop phs columns
        single_user_deduped_df.drop(columns=['phs'], inplace=True)
        single_user_deduped_df['phs'] = replacestring

        #for phsnumber in phslist:
        #    single_user_deduped_df.replace({phsnumber: ",".join(phslist)}).astype(str)
        #    #single_user_deduped_df = single_user_deduped_df.map(pd.Series({phsnumber:replacestring}))

        cleandflist.append(single_user_deduped_df)


final_df = pd.concat(cleandflist)

final_df.to_excel('/media/sf_VMShare/CRDCdbGaP/RUS_dedup_Approved_Requesters.xlsx', index=False)
