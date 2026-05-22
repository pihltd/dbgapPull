import pandas as pd
import os

reportdir = '/media/sf_VMShare/CRDCdbGaP/'

#final_df = pd.DataFrame()
dflist = []

for (root, dirs, files) in os.walk(reportdir):
    for f in files:
        if "approved_requesters" in f:
            phsstart = f.split(".")[0]
            phs = phsstart.split("_")[-1]
            print(f"Processing {f}")
            filename = f"{reportdir}{f}"
            temp_df = pd.read_csv(filename, sep="\t")
            temp_df['phs'] = phs
            dflist.append(temp_df)

final_df = pd.concat(dflist)

fullmerge = f"{reportdir}Full_Merged_Approved_Requesters.tsv"

final_df.to_csv(fullmerge, sep="\t", index=False)


