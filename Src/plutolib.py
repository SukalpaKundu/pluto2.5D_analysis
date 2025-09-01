## script for analysing 2.5D accretion disk simulations using PLUTO

## import packages

import numpy as np
import plutoplot as pp
import dask
from dask import delayed, compute



## define analysis functions

def mdot(folder="", nsnap = 0, ir = [0], theta_cut=0.15):

# computes the mass inflow through the disk at different radial indices


    sim  = pp.Simulation(folder, format="dbl")
    snap = sim[nsnap]

    rr, th, _ = snap.x1, snap.x2, snap.x3
    vr, vt, vp = snap.vx1, snap.vx2, snap.vx3
    TR  = snap.tr1
    rho = snap.rho

    dt = np.empty_like(th)
    dt[:-1] = th[1:] - th[:-1]
    dt[-1]  = th[-1] - th[-2]

    vr_in = np.where(vr < 0.0, vr, 0.0)   
    mask  = th > (np.pi/2 - theta_cut)

    acc = np.zeros(len(ir))
    wg  = np.sin(th) * dt * mask          
    
    for j, i1 in enumerate(ir):
        acc[j] = np.sum(
            -4.0*np.pi * rr[i1]**2 * rho[i1, :] * vr_in[i1, :] * TR[i1, :] * wg
        )
    return acc


def jdot(folder="", nsnap = 0, ir = [0], theta_cut=0.15):

# computes the angular momentum inflow through the disk at different radial indices

    sim  = pp.Simulation(folder, format="dbl")
    snap = sim[nsnap]

    rr, th, _ = snap.x1, snap.x2, snap.x3
    vr, vt, vp = snap.vx1, snap.vx2, snap.vx3
    Br, Bt, Bp = snap.Bx1, snap.Bx2, snap.Bx3
    TR  = snap.tr1
    rho = snap.rho

    dt = np.empty_like(th)
    dt[:-1] = th[1:] - th[:-1]
    dt[-1]  = th[-1] - th[-2]

    vr_in = np.where(vr < 0.0, vr, 0.0)   
    mask  = th > (np.pi/2 - theta_cut)

    out = np.zeros(len(ir))
    wg  = np.sin(th) * dt * mask          
    
    for j, i1 in enumerate(ir):
        out[j] = np.sum(
             (4.0*np.pi * rr[i1]**3) * ( rho[i1, :] * vp[i1,:] * vr_in[i1, :] -  Bp[i1,:] * Br[i1,:] ) * TR[i1, :] * wg
        )
    return out


def current(folder="", nsnap = 0, ir = [0], theta_cut=0.15):

# computes the magnetic current through the disk at different radial indices

    sim  = pp.Simulation(folder, format="dbl")
    snap = sim[nsnap]

    rr, th, _ = snap.x1, snap.x2, snap.x3
    vr, vt, vp = snap.vx1, snap.vx2, snap.vx3
    Br, Bt, Bp = snap.Bx1, snap.Bx2, snap.Bx3
    TR  = snap.tr1

    dt = np.empty_like(th)
    dt[:-1] = th[1:] - th[:-1]
    dt[-1]  = th[-1] - th[-2]
   
    mask  = th > (np.pi/2 - theta_cut) * (vr<0)

    out = np.zeros(len(ir))
    wg  = np.sin(th) * dt * mask          
    
    for j, i1 in enumerate(ir):
        out[j] = np.sum(
             (4.0*np.pi*rr[i1]**2) * ( rr[i1] * Bp[i1,:] ) * TR[i1, :] * wg
        )
    return out

def time(folder="", nsnap = 0, OMG = 0.1):

# computes thee timing array of all the snapshots

    sim  = pp.Simulation(folder, format="dbl")
    snap = sim[nsnap]
    return OMG * snap.t / 6.28




## wrap inside parallel architecture

## folder =  location of output .dbl and .out files
## num    =  array of integers denoting the snapshots to be analysed
## OMG    =  angular velocity of the star in code units

class PLUTO_SIM2D:
    def __init__(self,folder,num,OMG):
        
        self.folder = folder
        self.num    = num
        self.OMG    = OMG

    def get_time(self):
        tasks = [delayed(time)(self.folder, idx, OMG = 0.1) for idx in self.num]
        return list(compute(*tasks))
    
    def get_grid(self):

        sim     = pp.Simulation(self.folder, format="dbl")
        
        snap = sim[self.num[0]]
        rr, th, _ = snap.x1, snap.x2, snap.x3
        
        return rr, th
    
    def accretion(self, ir = [0], theta_cut = 0.15):
        
        tasks = [delayed(mdot)(folder=self.folder, nsnap = idx, ir = ir, theta_cut=0.15) for idx in self.num]
        acc   = compute(*tasks)
        acc   = np.vstack(acc)
        
        return acc
    
    def Jdot(self, ir = [0], theta_cut = 0.15):
        
        tasks = [delayed(jdot)(folder=self.folder, nsnap = idx, ir = ir, theta_cut=0.15) for idx in self.num]
        out   = compute(*tasks)
        out   = np.vstack(out)
        
        return out  
    
    def JB(self, ir = [0], theta_cut = 0.15):
        
        tasks = [delayed(current)(folder=self.folder, nsnap = idx, ir = ir, theta_cut=0.15) for idx in self.num]
        out   = compute(*tasks)
        out   = np.vstack(out)
        
        return out  
