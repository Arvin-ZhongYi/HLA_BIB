import os
import subprocess
# from collections import defaultdict
# import VinaFunctions
from pymol import cmd
import pandas as pd
import csv
import argparse

def parse_adcp_table_to_csv(input_file, output_file):
    in_table = False
    header_lines = []
    data_lines = []

    with open(input_file) as f:
        for line in f:
            line = line.rstrip()

            # Identify the start of the table
            if 'mode |' in line:
                in_table = True
                header_lines.append(line)
                continue

            if not in_table:
                continue

            # Retrieve the second row of the header
            if len(header_lines) == 1:
                header_lines.append(line)
                continue

            # Skip this line
            if line.strip().startswith('-----'):
                continue

            # End of blank line
            if not line.strip():
                continue

            # Collect actual data rows
            if line.strip()[0].isdigit():
                data_lines.append(line)

    if len(header_lines) < 2:
        print("❗ The complete header could not be found")
        return

    # Parse two rows of headers and merge the field names
    header1 = [h.strip() for h in header_lines[0].split('|')]
    header2 = [h.strip() for h in header_lines[1].split('|')]

    # Combine field names and units
    final_header = []
    for h1, h2 in zip(header1, header2):
        if h2:
            final_header.append(f"{h1} ({h2})")
        else:
            final_header.append(h1)

    # Write to CSV
    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(final_header)

        for line in data_lines:
            parts = line.split()
            writer.writerow(parts)

    print(f"✅ Parse to: {output_file}")


parser = argparse.ArgumentParser(description='Arguments of batch ADCP.')
parser.add_argument('--ligand_name', type=str, help='Name of test ligand')
parser.add_argument('--start_pep_id', type=int, default=0, help='Start index of peptides')
parser.add_argument('--end_pep_id', type=int, default=-1, help='End index of peptides')
args = parser.parse_args()

adcp = '/path/to/ADFRsuite_x86_64Linux_1.0/clean_install/bin/adcp' ## Modify to your own ADCP paht
base_path = './Data'
base_pdb = f'{base_path}/ADCP_inputs/5701_Abacavir_Chai.pdb' ## Swich to f'{base_path}/ADCP_inputs/5701_Chai.pdb' to run with no compound
tf_path = f'{base_path}/Vina_inputs/MHC_Motif_Atlas_5701'
adcp_in_path = f'{base_path}/ADCP_inputs/MHC_Motif_Atlas_5701'
# folders = sorted([f for f in os.listdir(tf_path) if f.startswith('pep')])

peps = sorted([p for p in os.listdir(adcp_in_path) if p.endswith('.pdb')])
drug = args.ligand_name #'Abacavir'
target = f'{base_path}/ADCP_inputs/Chai_pred_pdb/HLA_5701_{drug}/5701_{drug}_Chai.trg'
# target = f'{base_path}/ADCP_inputs/5701_Chai.trg' ## For no compound
if args.end_pep_id > args.start_pep_id:
    peps_sub = peps[args.start_pep_id:args.end_pep_id]
else:
    peps_sub = peps[args.start_pep_id:]
for pep in peps_sub:
    temp = f'temp_{pep[:-4]}'
    comd0 = f'mkdir -p {base_path}/ADCP_results/{drug}/{temp}'
    comd1 = f'cd {base_path}/ADCP_results/{drug}/{temp}'
    comd2 = f'cp {target} .'
    comd3 = f'cp {adcp_in_path}/{pep} .'
    # comd3 = 'source activate vina'
    comd4 = f'{adcp} -t 5701_{drug}_Chai.trg -i {pep} -N 20 -n 1000000 -o {pep[:-4]} -rmsd 2 | tee adcp.log'
    comd = f'{comd0} && {comd1} && {comd2} && {comd3} && {comd4}'
    subprocess.run(comd, shell=True, check=True)
    try:
        parse_adcp_table_to_csv(f"{base_path}/ADCP_results/{drug}/{temp}/adcp.log", f"{base_path}/ADCP_results/{drug}/MHC_Motif_Atlas_5701/adcp_result_{pep}.csv")
        adcp_results = pd.read_csv(f"{base_path}/ADCP_results/{drug}/MHC_Motif_Atlas_5701/adcp_result_{pep}.csv")
    except Exception as e:
        print("An error has occurred:", e)        
    else:        
        if adcp_results.shape[0] >10:
            adcp_results = adcp_results.iloc[0:10,]
        best_pose = adcp_results.loc[adcp_results['clust. (size)'].idxmax()]
        best_mode = int(best_pose['mode'])
        comd0 = f'cd {base_path}/ADCP_results/{drug}'
        comd1 = f'cp ./{temp}/{pep[:-4]}_ranked_{best_mode}.pdb ./MHC_Motif_Atlas_5701/adcp_result_{pep}'
        comd2 = f'rm -rf ./{temp}/5701_{drug}_Chai.trg'
        comd3 = f'tar -czvf ./MHC_Motif_Atlas_5701/adcp_result_{pep}.tar.gz ./{temp}'
        comd4 = f'rm -rf ./{temp}'
        comd = f'{comd0} && {comd1} && {comd2} && {comd3} && {comd4}'
        subprocess.run(comd, shell=True, check=True)
