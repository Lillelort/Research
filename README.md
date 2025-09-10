# Structure‑to‑Clinic Compiler (No/Low‑Code)

Design **small‑molecule stabilizers** (pharmacochaperones) to correct **misfolded GPCR variants** using **Boltz‑2** predictions — with **copy/paste only**.

### What you get
- **01_setup_dependencies.ipynb** – one‑click environment setup (RDKit + optional Boltz‑2).
- **02_process_variant_structures.ipynb** – form‑based target & variant intake; builds inactive/active state placeholders; pocket map stubs.
- **03_design_stabilizers.ipynb** – no‑code enumeration, property filters, optional Boltz‑2 scoring (inactive‑state stabilization), and export of CSV/PDF.

### Quick start (Colab)
1) Upload this ZIP to Google Drive and unzip (or open each notebook directly via Colab).
2) Open **01_setup_dependencies.ipynb** → **Run all** → (optional) paste your private Boltz‑2 wheel or repo URL when prompted.
3) Open **02_process_variant_structures.ipynb** → fill the text boxes (e.g., Target `GPR183`, UniProt `Q9NPB9`, variants like `E123K,A200T`) → **Run all**.
4) Open **03_design_stabilizers.ipynb** → (optional) upload seed ligands → **Run all** → get **results/top_hits.csv** and **results/top_hits.pdf**.

See **GUIDE.md** for step‑by‑step screenshots and “last connection steps” to enable Boltz‑2.
