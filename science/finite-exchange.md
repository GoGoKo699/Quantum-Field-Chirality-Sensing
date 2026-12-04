# Field chirality during a finite exchange pulse

The three unknown local fields can remain on during the exchange that routes the spin states. The two settings use the same pair of singlets and the same detector. Reverse the control schedule to cancel every contribution that is even under field inversion. For a constant isotropic exchange pulse, the first surviving term has a definite sign over a finite range of pulse areas.

## Model and sign guarantee

Let $`A=|S_{12}S_{34}\rangle\langle S_{12}S_{34}|`$ and $`Q=S_{12}T_{34}`$, where $`S_{ij}`$ and $`T_{ij}`$ project onto the singlet and triplet. Write $`P=\mathrm{SWAP}_{23}`$ and $`K=\sum_{j=1}^3\mathbf b_j\cdot\boldsymbol\sigma_j/2`$. Spin 4 is sheltered. The static fields satisfy $`\|\mathbf b_j\|\le B`$, and their ordered triple product is $`\chi=\mathbf b_1\cdot(\mathbf b_2\times\mathbf b_3)`$.

Let $`t>0`$ be the free dwell and $`\tau\ge0`$ the pulse duration. For $`\tau>0`$, the exchange coupling is constant and has area $`\alpha=J_{23}\tau`$. Up to a scalar phase the two controls are

```math
U=e^{-itK},\qquad W=e^{-i(\alpha P/2+\tau K)}.
```

The $`\tau=0`$ endpoint denotes an ideal instantaneous pulse at fixed area. Both settings begin with $`A`$ and report the event $`Q`$. The forward setting applies $`F=WU`$, and the reverse setting applies $`R=UW`$. Let their event rates be $`p_F,p_R`$. With $`T=t+\tau`$ and $`r=3BT`$, the contrast obeys

```math
p_F-p_R=\sin^2(\alpha/2)\,\frac{\chi\,t T^2}{8}+\mathcal R,\qquad
|\mathcal R|\le 2|\chi|\,t T^2\,[r\sinh r+3(\cosh r-1)].
```

For $`\alpha\in[\pi/2,3\pi/2]`$ and $`r\le0.07`$, a nonzero $`\chi`$ gives the sign of $`p_F-p_R`$ and $`|p_F-p_R|\ge |\chi|t T^2/32`$. This bound is uniform in the positive dwell fraction $`t/T`$.

## Why reversing the schedule works

Spin time reversal $`\Theta=(i\sigma_y)^{\otimes 4}\mathcal K`$, with $`\mathcal K`$ denoting conjugation in the computational basis, flips $`K`$ and preserves isotropic exchange. The antiunitary conjugation changes the sign of $`i`$, so
$`R(\mathbf b)=\Theta F(-\mathbf b)^\dagger\Theta^{-1}`$.
For a shaped exchange pulse, this identity holds when the reverse setting also reverses the pulse envelope. The singlet source and both pair-spin projections are fixed by spin time reversal.

For any time-reversal-invariant projection $`E`$, the survival of $`E/\operatorname{Tr}E`$ in $`E`$ agrees under a unitary $`V`$ and its reciprocal $`\Theta V^\dagger\Theta^{-1}`$. The survival is the sum of squared transition amplitudes between basis states in the same subspace, divided by its dimension. Reciprocity interchanges the input and output basis states and leaves that sum unchanged.

Use $`Q=S_{12}\otimes I_{34}-A`$. The contribution from $`A`$ is a rank-one survival. For the $`S_{12}`$ term, trace out spin 4 before applying either setting. Neither setting acts on it, and the singlet on 34 gives the reduced source $`S_{12}\otimes I_3/2`$. The $`S_{12}`$ term is therefore a rank-two survival on spins 123. Applying reciprocity to the two terms gives

```math
p_R(\mathbf b)=p_F(-\mathbf b).
```

The experiment reverses the order of operations while the fields stay fixed. At $`t=0`$ a constant pulse is its own reversed schedule, so the inversion-odd contrast vanishes there.

## Cubic coefficient

Multiply all fields by a book-keeping parameter $`\lambda`$. Set $`K_\pm=(K\pm PKP)/2`$. The interaction-picture generator during the pulse is

```math
G(u)=K_++\cos(\alpha u)K_-+i\sin(\alpha u)PK_-,
\qquad 0\le u\le 1 .
```

Write $`D=\int_0^1 G(u)\,du`$ and $`M=\int_0^1du\int_0^u dv\,G(u)G(v)`$. Put $`W_0=\cos(\alpha/2)I-i\sin(\alpha/2)P`$ and choose a unit vector $`a`$ spanning $`A`$. The amplitude $`QW_0 a`$ is zero because $`W_0`$ preserves total spin, $`a`$ has spin zero, and $`Q`$ has spin one. The first two amplitude coefficients are

```math
v_1=-iQW_0(tK+\tau D)a,\qquad
v_2=-QW_0(t^2K^2/2+t\tau DK+\tau^2M)a .
```

The coefficient of $`\lambda^3`$ in the contrast is $`4\operatorname{Re}\langle v_1,v_2\rangle`$. It is invariant under a common proper rotation of the fields. The only invariant rank-three tensor is a multiple of the Levi-Civita tensor, and using any field twice gives zero under this contraction. Hence the coefficient is proportional to $`\chi`$ and can be evaluated at the orthonormal triad $`(e_x,e_y,e_z)`$.

For the contraction, set $`L=(K_+,K_-,iPK_-)`$, $`f=(1,\cos(\alpha u),\sin(\alpha u))`$, and use $`D=\sum_j L_j\int_0^1 f_j`$, $`M=\sum_{j,k}L_j L_k\int_0^1 du\,f_j(u)\int_0^u dv\,f_k(v)`$. Substitution in the two amplitudes with $`K=(X_1+Y_2+Z_3)/2`$ gives

| Duration monomial | Coefficient of the contrast |
| --- | --- |
| $`t^3`$ | $`\sin^2(\alpha/2)/8`$ |
| $`t^2\tau`$ | $`\sin^2(\alpha/2)/4`$ |
| $`t\tau^2`$ | $`\sin^2(\alpha/2)/8`$ |
| $`\tau^3`$ | 0 |

The first row also follows by applying the same contraction to the instantaneous pulse $`W_0`$. The last follows from the pulse-only reciprocity identity. The two middle rows account for the concurrent exchange and field evolution.

## Uniform remainder

For a coefficient of field degree $`k`$, the density-matrix Dyson expansion contains $`k`$ commutators. Each has induced trace-norm bound $`3B`$ after the field-free control is removed. Differentiating with respect to $`t`$ acts on the free-dwell exponential. The remaining ordered times have total volume at most $`T^{k-1}/(k-1)!`$ by summing over the number of pulse and dwell insertions.

By a proper change of axes take the field coordinates to be $`(x,0,0),(u,y,0),(v,w,z)`$, so $`\chi=xyz`$. If any one of $`x,y,z`$ is zero, the fields are coplanar. On a coplanar triad inversion is a common proper half-turn, so each odd coefficient vanishes. It also vanishes at zero dwell by reciprocity. Apply the fundamental theorem of calculus in $`t,x,y,z`$ from these zero faces. On this integration domain the field bound remains $`B`$. The three coordinate derivatives choose $`k(k-1)(k-2)`$ distinct commutator factors, and the derivative of each chosen factor has norm at most one. For the odd degree $`k`$, subtraction of the inverted rate gives a factor of two. Each such coefficient is therefore bounded by

```math
2|\chi|t\,\frac{k(k-1)(k-2)}{(k-1)!}\,
(3B)^{k-3}T^{k-1}.
```

Summing over odd $`k\ge5`$ and taking $`j=k-3`$ gives the stated sum $`2|\chi|t T^2\sum_{j\ge2,\ j\ {\rm even}}(j+3)r^j/j!`$. The operator-norm bounds ensure absolute convergence on the finite domain. For the claimed sign window, $`2[r\sinh r+3(\cosh r-1)]<1/32`$ at $`r=0.07`$ and the expression increases with $`r`$.

## Sensing cost

The event remains dark at zero field even during the pulse. A unitary Duhamel bound gives $`p_F,p_R\le(3BT/2)^2`$. With the chirality promise $`|\chi|\ge\chi_0>0`$, a paired difference of event indicators has this quadratic order of variance and a gap of order $`\chi_0 t T^2`$. Bernstein's inequality bounds the number of sensing trials at error probability $`\delta`$ by

```math
N=O\!\left(\frac{B^2}{\chi_0^2\,t^2 T^2}\log\frac1\delta\right).
```

For a dwell fraction bounded below, the power of $`T`$ matches the [fresh-round converse](converse.md#the-rate-bound-holds-with-arbitrary-sheltered-spins) at fixed $`B,\chi_0`$. The converse also allows interaction-picture evolution with field-independent rotationally invariant controls during a total field action time $`T`$. For a randomly rotated inversion pair the linear amplitude has zero Haar mean in either sign. The ordered-integral remainder in operator norm is bounded by $`(3BT/2)^2/2`$. Applying the square-root probability argument to this interaction picture gives the one-round affinity $`1-O(B^4T^4)`$ uniformly over controls, outcomes and classical adaptation with fresh probes. This is a total-action-time bound at fixed confidence or with the stated logarithmic confidence factor.

The pulse duration is charged to $`T`$. For fixed nonzero area its shortening increases the exchange strength. Preparation, readout and reset still contribute to wall time. The quantitative sign window assumes the same field triad within each sensing run, the specified rectangular pulse with matched area, a sheltered fourth spin and the ideal invariant detector. The [detector analysis](robustness.md) addresses common offsets and unequal readout channels. For other reciprocal pulse envelopes the inversion-odd identity holds, while the cubic coefficient requires its own evaluation.
