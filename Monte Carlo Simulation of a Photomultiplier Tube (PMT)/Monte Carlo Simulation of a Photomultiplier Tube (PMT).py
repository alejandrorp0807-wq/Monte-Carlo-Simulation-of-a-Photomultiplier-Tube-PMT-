import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

def poisson_pmf(k: np.ndarray, lam: float) -> np.ndarray:
    """Poisson probability mass function using scipy (safe for large k)."""
    return poisson.pmf(k, lam)

def simulate_dynode(lam: float, n_samples: int = 1000) -> np.ndarray:
    """Simulate electron emissions at a single dynode using Poisson distribution."""
    return np.random.poisson(lam=lam, size=n_samples)

def simulate_photomultiplier(num_dynodes: int, lam: float, n_samples: int = 1000):
    """Simulate electron amplification across multiple dynodes."""
    return [simulate_dynode(lam, n_samples) for _ in range(num_dynodes)]

# Parameters
num_dynodes = 6
lam = 7
n_samples = 1000

# Run simulation
amplifications_per_dynode = simulate_photomultiplier(num_dynodes, lam, n_samples)

# Plot distributions for each dynode
plt.figure(figsize=(12, 6))
for i, amplifications in enumerate(amplifications_per_dynode):
    values, counts = np.unique(amplifications, return_counts=True)
    pmf = poisson_pmf(values, lam)

    plt.subplot(2, 3, i+1)
    plt.bar(values, counts / counts.sum(), color='skyblue', edgecolor='black', alpha=0.7, label="Simulated")
    plt.plot(values, pmf, 'r-', linewidth=2, label="Poisson PMF")
    plt.xlabel('Electrons emitted')
    plt.ylabel('Probability')
    plt.title(f'Dynode {i+1}')
    plt.legend()
    plt.grid(True)

plt.tight_layout()
plt.show()

# Most probable emissions per dynode
most_probable = [np.argmax(np.bincount(ampl)) for ampl in amplifications_per_dynode]

# Plot the most probable electron count per dynode
plt.figure(figsize=(10, 4))
plt.bar(range(1, num_dynodes + 1), most_probable, color='orange', edgecolor='black')
plt.xlabel('Dynode')
plt.ylabel('Most probable electrons emitted')
plt.title('Most probable electron emission per dynode')
plt.xticks(range(1, num_dynodes + 1))
plt.grid(True)
plt.show()

# Amplification summary
print("Most probable electrons emitted at each dynode:", most_probable)
for i, n in enumerate(most_probable, start=1):
    print(f"Dynode {i}: {n} electrons")

total_amplification = np.prod(most_probable)
print("\nTotal amplification of the photomultiplier:", total_amplification)
