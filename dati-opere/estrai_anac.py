"""Tiene le coppie CIG-CUP di ANAC i cui CUP sono nell'estratto OpenCUP del FVG.

Uso: python3 estrai_anac.py cup_csv.csv opencup_fvg_lavori_pubblici.csv.gz > anac_cig_cup_fvg.csv
"""
import sys
import pandas as pd

anac, opencup = sys.argv[1], sys.argv[2]
cup_fvg = set(pd.read_csv(opencup, sep=";", dtype=str, usecols=["CUP"]).CUP)
coppie = pd.read_csv(anac, sep=";", dtype=str)
coppie = coppie[coppie.CUP.isin(cup_fvg)].drop_duplicates()
coppie.sort_values(["CUP", "CIG"]).to_csv(sys.stdout, index=False)
