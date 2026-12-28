from pathlib import Path
import csv, hashlib, subprocess, sys
import numpy as np
root=Path(__file__).resolve().parent
src=root
def read(name):
    return np.loadtxt(src/name,delimiter=',',skiprows=1)
def check_cooler():
    a=np.genfromtxt(src/'cycle_budget.csv',delimiter=',',names=True)
    w=a['piston_acoustic_in_W']
    q=a['Q_coldHX_signed_W']
    assert len(w)==10
    print('Piston range / mean and extraction drift (%)',100*np.ptp(w)/w.mean(),100*(q[-1]/q[0]-1))

if __name__=='__main__':
    check_cooler()
