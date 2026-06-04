import os
from prody import *
import pandas as pd
import VinaFunctions
base_path = "/proj/arvin_data/users/x_yizho/JupyterWorkSpace/tfold_workspace"
tf_path = f'{base_path}/TFold_outputs/MHC_Motif_Atlas_5701'
datasets = sorted([f for f in os.listdir(tf_path) if f.startswith('pep') and os.path.isdir(os.path.join(tf_path, f))])
for dataset in datasets[3:]: 
    best_models = pd.read_csv(f'{tf_path}/{dataset}/best_models.csv')
    dataset=f'MHC_Motif_Atlas_5701/{dataset}'
    model_ids = best_models['model_id']
    pmhc_ids = best_models['pmhc_id']
    for m, p in zip(model_ids, pmhc_ids):
        try:
            VinaFunctions.receptor_pre(base_path, dataset, receptor_id=p,
                 size_x=25, size_y=20, size_z=20,
                 adj_x=0, adj_y=3, adj_z=0,
                 receptor_source="TFold", model_id=m, 
                 need_download = False,binding_region="")
        except Exception as e:
            print('Error: ',e)