
import logging
import shutil
from pathlib import Path

import numpy as np
import pandas as pd

from chai_lab.chai1 import run_inference

logging.basicConfig(level=logging.INFO)  # control verbosity

# We use fasta-like format for inputs.
# - each entity encodes protein, ligand, RNA or DNA
# - each entity is labeled with unique name;
# - ligands are encoded with SMILES; modified residues encoded like AAA(SEP)AAA

# Example given below, just modify it

base_path = './'
compounds = pd.read_csv(f'{base_path}/Test_drug.csv')
names = compounds['Test_drug']
smiles = compounds['SMILES']

for name, smile in zip(names, smiles):
    example_fasta = f"""
>protein|name=HLA-5701
GSHSMRYFYTAMSRPGRGEPRFIAVGYVDDTQFVRFDSDAASPRMAPRAPWIEQEGPEYWDGETRNMKASAQTYRENLRIALRYYNQSEAGSHIIQVMYGCDVGPDGRLLRGHDQSAYDGKDYIALNEDLSSWTAADTAAQITQRKWEAARVAEQLRAYLEGLCVEWLRRYLENGKETLQRA
>ligand|name={name}
{smile}
""".strip()
    
    fasta_path = Path(f"{base_path}/HLA_5701_{name}.fasta")
    fasta_path.write_text(example_fasta)
    
    # Inference expects an empty directory; enforce this
    output_dir = Path(f"{base_path}/Chai_pred_pdb/HLA_5701_{name}")
    if output_dir.exists():
        logging.warning(f"Removing old output directory: {output_dir}")
        shutil.rmtree(output_dir)
    output_dir.mkdir(exist_ok=True)
    
    candidates = run_inference(
        fasta_file=fasta_path,
        output_dir=output_dir,
        # 'default' setup
        num_trunk_recycles=3,
        num_diffn_timesteps=200,
        seed=42,
        device="cuda:0",
        use_esm_embeddings=True,
    )
    
    cif_paths = candidates.cif_paths
    agg_scores = [rd.aggregate_score.item() for rd in candidates.ranking_data]
    
    
    # Load pTM, ipTM, pLDDTs and clash scores for sample 2
    # scores = np.load(output_dir.joinpath("scores.model_idx_2.npz"))
