# HLA_BIB
Offical repository of the paper: _Prediction of drug hypersensitivity by comprehensive modeling of HLA-peptidomes_
Please cite: Yi Zhong, Volker M Lauschke, Yi Wang, Yitian Zhou, Prediction of drug hypersensitivity by comprehensive modeling of HLA-peptidomes, Briefings in Bioinformatics, Volume 27, Issue 4, July 2026, bbag350, https://doi.org/10.1093/bib/bbag350
        
        
        
        
## 1. Enviroment setup
- TFold(https://github.com/v-mikhaylov/tfold-release)
- ProDy(Version 2.4.0, https://github.com/prody/ProDy)
- PyMOL(Version 3.1, https://github.com/schrodinger/pymol-open-source)
- Scrubber (Version 0.1.1, https://github.com/forlilab/molscrub)
- AutoDockTools(part of MGLTools 1.5.7, https://ccsb.scripps.edu/mgltools/)
- AutoDock Vina(Version 1.2.6, https://github.com/ccsb-scripps/AutoDock-Vina)
- Chai-1(https://github.com/chaidiscovery/chai-lab)
- AutoDockFR suite(Version 1.0, https://ccsb.scripps.edu/adfr)
- AutoDock CrankPep(ADCP, version 1.1, https://github.com/ccsb-scripps/ADCP)
- Other necessary packages:`conda env create -f docking.yml`, `conda env create -f tfold-env.yml` and `conda env create -f Chai.yml`
## 2. HLA-peptide complexes modeling by TFold
- ./Data/TFold_inputs: input data tables for generating HLA-peptide complex structures by TFold
- ./Data/TFold_outputs: storage of TFold outputs, generating during next step
- Run `conda activate tfold-env & <TFold-release path>/model_pmhcs.sh ./Data/<target_allele_piptides.csv> ./Data/TFold_outputs/<target_allele_piptides>`to generate HLA-peptide complexes by TFold 
## 3. Candidate compounds docking onto HLA-peptide complexes by Vina
- ./Data/Vina_inputs: SMILES list of candidate compounds
- ./Data/Vina_outputs: storage of Vina docking outputs, generating during next step
- Run `conda activate docking & python receptor_preparation_docking.py --ligand_name {ligand}` to dock candidate compound onto HLA-peptide complexes _(Please modify annotated paths in the script to your own path)_
## 4. Benchmarking different HLA-compound complexes generating tools
- ./Benchmarking: PyMOL projects for the performance comparison among different HLA-compound complexes generating tools _(You will need to use the PyMOL GUI version to open them)_
## 5. Peptide repertoire docking onto HLA-compound complexes by ADCP
- ./Data/ADCP_inputs: HLA-compound complexes generating by Chai-1 and peptide structures modelling by TFold
- ./Data/ADCP_results: storage of ADCP docking outputs, generating during next step
- Run `cd ./Data/ADCP_inputs & conda activate Chai & python chai_pred_hla_compounds_batch.py` to generate HLA-compound complexes using Chai-1 _(Please modify annotated paths in the script to your own path)_
- Run `conda activate docking & python ADCP_batch_docking.py --ligand_name {ligand}` to dock the whole peptide repertoire onto target HLA-compound complex by ADCP _(Please modify annotated paths in the script to your own path)_
## 6. Discriminative modeling for predicting drug-induced HLA-B*57:01 hypersensitivity risk
- ./Modeling: storage of finalized support vector machine (SVM) model and corresponding performance metrics _(You will need to open them in R enviroment)_


