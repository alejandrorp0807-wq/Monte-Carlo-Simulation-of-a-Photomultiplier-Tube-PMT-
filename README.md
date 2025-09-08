# Monte Carlo Simulation of a Photomultiplier Tube (PMT)

This project implements a Monte Carlo simulation of a **photomultiplier tube (PMT)**, modeling electron amplification across multiple dynodes. Each dynode’s behavior is simulated using **Poisson statistics**, visualized through probability distributions, and the overall gain is calculated.  

## Features
- Simulation of electron emission at each dynode  
- Monte Carlo approach to stochastic amplification  
- Probability distributions of emitted electrons  
- Computation of most probable emission per dynode  
- Total amplification factor across the PMT  
- Clear data visualization with matplotlib  

## Requirements
- Python 3.8+  
- NumPy  
- Matplotlib  

Install dependencies with:  
```bash
pip install numpy matplotlib
