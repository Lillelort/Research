# GUIDE — Last Connection Steps & How to Run (No Coding)

## A) One‑time: set up in Google Colab
1. Open Google Colab → **File ▸ Upload notebook** → upload each `.ipynb` from this ZIP *or* upload the whole ZIP to Drive and open from there.
2. In **Runtime ▸ Change runtime type**, pick **Python 3**.

## B) Enable Boltz‑2 (optional but recommended)
You need either:
- a **wheel URL** (e.g., `https://.../boltz2-*.whl`), or
- a **private Git repo URL** (`https://token@github.com/owner/boltz2.git`).

**Steps**
1. Open **01_setup_dependencies.ipynb**.
2. In the cell “Optional: Install Boltz‑2”, **paste** your wheel/repo URL into the text box `boltz2_source` and run the cell.
3. If your repo requires a token, put it in the URL (personal access token) or connect Colab to GitHub when prompted.
4. Run the rest of the notebook. You should see `✅ Boltz-2 install attempted`.

> If you don’t have access yet, **leave it blank**. The notebooks will use a **stub** (see `boltz2_stub.py`).

## C) Run the pipeline (copy/paste only)
1. Open **02_process_variant_structures.ipynb**.
   - Fill **Target name** (e.g., `GPR183`) and **UniProt ID** (e.g., `Q9NPB9`).
   - Enter variants like `E123K,A200T,L276P` (comma separated).  
   - (Optional) Upload PDB/MODEL files if you have them.
   - Run all cells. You’ll get `work/states/inactive.pdb` and `active.pdb` placeholders plus a simple pocket map.

2. Open **03_design_stabilizers.ipynb**.
   - (Optional) Upload seed ligands (SDF/SMI).
   - Click **Run all**. The notebook:
     - Enumerates chemotypes and adds useful **tert‑OH toggles**.
     - Filters by properties (MW, cLogP, HBD/HBA, rotors).
     - If Boltz‑2 is installed, it will score **inactive vs active** state stabilization and compute an **inactive‑bias** score (more negative = better pharmacochaperone candidate).
     - Exports **results/top_hits.csv** and **results/top_hits.pdf**.

## D) What to do with the results
- Pick 10–30 **synthesizable** ideas from `top_hits.csv`.
- Test in **cell rescue assays** (surface ELISA or HiBiT, CETSA/LiP‑MS).
- Feed the outcomes back into the notebook (CSV upload cell) to re‑rank and iterate.

## E) Troubleshooting
- **“Module not found: rdkit”**: rerun **01_setup_dependencies.ipynb**.
- **Boltz‑2 won’t install**: verify your wheel/repo URL & token; otherwise leave blank and use the stub.
- **File not found**: ensure you ran the preceding notebook; folders `data/`, `work/`, `results/` are created automatically.

## F) Local (Conda) alternative
1. `conda env create -f environment.yml`
2. `conda activate s2c`
3. `jupyter notebook` → open the notebooks and run them.  
(For Boltz‑2, run `pip install <your_boltz2_whl_or_repo>` inside the env.)

You’re ready. If you want me to wire Boltz‑2 scoring calls into your private API, paste the function signature and I’ll drop it into the scoring cell for you.
