#!/usr/bin/env python3
"""Obtain PHMSA pipeline incident tables.

Primary path: clone/extract from the public phmsa_clean mirror of PHMSA incident
files (jmceager/phmsa_clean), which redistributes PHMSA operator-submitted incident
records. Prefer the official PHMSA flagged-incidents ZIP when network allows:
https://www.phmsa.dot.gov/sites/phmsa.dot.gov/files/data_statistics/pipeline/PHMSA_Pipeline_Safety_Flagged_Incidents.zip
"""
from pathlib import Path
import subprocess, shutil
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/"data"; DATA.mkdir(parents=True, exist_ok=True)
target = DATA/"all_inc.csv"
if not target.exists():
    tmp = ROOT/"_tmp_phmsa_clean"
    if tmp.exists(): shutil.rmtree(tmp)
    subprocess.check_call(["git","clone","--depth","1","https://github.com/jmceager/phmsa_clean.git",str(tmp)])
    shutil.copy2(tmp/"data"/"all_inc.csv", target)
    print("copied from phmsa_clean mirror")
print("done", target, target.stat().st_size)
