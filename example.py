import sys
sys.path.append('./Src/') ##  to be replaced with location of the Src folder as per neecessity
from plutolib import *
import numpy as np
import matplotlib.pyplot as plt




folder = "/path/to/folder/containing/dbl/outputs"
num    = np.linspace(0,100,101).astype('int')          # the output snapshots to be analysed
pluto  = PLUTO_SIM2D(folder=folder,num=num, OMG = 0.1) # OMG = star's angular velocity
ir     = [0,50,80]                                     # rr[ir[1/2/3...]] denote the radial distances at which we need measurements
mdot   = pluto.accretion(ir=ir)
tt     = pluto.get_time()
rr,th  = pluto.get_grid()

fontsize = 20

for i,i1 in enumerate(ir):
	plt.plot(tt,mdot[:,i],label="r="+f"{rr[i1]:.2f}")
plt.yscale('log')
plt.xlabel(r"$t$",fontsize=fontsize)
plt.ylabel(r"$\dot{M}$",fontsize=fontsize)
plt.legend(fontsize=fontsize)
plt.tight_layout()
plt.savefig("mdot.png",dpi=300)

