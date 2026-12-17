import numpy as np
import matplotlib.pyplot as plt

# GIVEN
sx, sy, txy, Sy = 120, -60, 40, 250

# STEP 1: Principal Stresses
avg = (sx + sy)/2
R = np.sqrt(((sx - sy)/2)*2 + txy*2)
s1, s2 = avg + R, avg - R

# STEP 2: Von Mises
svm = np.sqrt(s1*2 - s1*s2 + s2*2)

# STEP 3: FOS & Result
FOS = Sy / svm
print(f"s1={s1:.2f}, s2={s2:.2f}, svm={svm:.2f} MPa, FOS={FOS:.3f}, {'SAFE' if svm<Sy else 'FAIL'}")

# PLOT 1: Mohr's Circle
th = np.linspace(0, 2*np.pi, 400)
plt.figure(figsize=(5,5))
plt.plot(avg + R*np.cos(th), R*np.sin(th), 'b-', lw=2)
plt.plot([sx, sy], [txy, -txy], 'r--'); plt.plot(sx, txy, 'ro'); plt.plot(sy, -txy, 'ro')
plt.axhline(0, c='k', lw=0.5); plt.axvline(0, c='k', lw=0.5)
plt.title("Mohr's Circle"); plt.xlabel("σ (MPa)"); plt.ylabel("τ (MPa)")
plt.grid(True, alpha=0.3); plt.axis('equal'); plt.show()

# PLOT 2: Yield Locus
t = np.linspace(0, 2*np.pi, 500)
u = np.sqrt(2)*Sy*np.cos(t); v = np.sqrt(2/3)*Sy*np.sin(t)
e1 = (u - v)/np.sqrt(2); e2 = (u + v)/np.sqrt(2)
plt.figure(figsize=(6,6))
plt.plot(e1, e2, 'b-', label='Von Mises')
plt.plot(s1, s2, 'ro', ms=8, label=f'Design ({s1:.1f},{s2:.1f})')
plt.plot([0, s1*FOS], [0, s2*FOS], 'r:')
plt.axhline(0, c='k', lw=0.5); plt.axvline(0, c='k', lw=0.5)
plt.title(f'Yield Locus - SAFE, FOS={FOS:.3f}')
plt.xlabel("σ1 (MPa)"); plt.ylabel("σ2 (MPa)")
plt.grid(True, alpha=0.3); plt.axis('equal'); plt.legend(); plt.show()