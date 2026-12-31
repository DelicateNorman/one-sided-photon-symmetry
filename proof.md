# One-sided tests for symmetry of internal photon states

Assume one photon in each of $N$ input ports, three internal modes and no extra ports. A network $U\in U(N)$ acts on spatial modes alone. Count all output photons without resolving their internal states. The test must always accept internal states in $\mathcal S=\operatorname{Sym}^N(\mathbb C^3)$. Its error is the maximum acceptance probability on $\mathcal S^\perp$, with the input fixed before private classical randomization. Let $\beta_N$ be the infimum error over such tests.

**Results for review.** Along odd primes,
$$
 \liminf N^2\beta_N\ge \tfrac12,\qquad
 \beta_N\le\frac1{N-2}.
$$
For every $N\ge8$ we also have $\beta_N\ge1/[96(N^2-2)]$. The upper value is optimal under an additional condition of exact rejection on a particular single-tag subspace. Without that condition, even $N=5$ admits a strict improvement to $1/4$. The asymptotic gap remains.

## 1. Minimal acceptance and tags

Let $c_s$ denote the amplitude at occupation $s$ with all internal modes equal to 0. For any input in $\mathcal S$ the spatial probabilities are $|c_s|^2$. For example, in first quantization the simultaneous symmetrization of spatial and internal variables factors for symmetric internal states, leaving the same spatial state as with all internal modes equal. Consequently the test must accept every outcome in
$$
 \mathcal A_U=\{s:c_s\ne0\}
$$
for almost every sampled $U$. This follows already by requiring unit acceptance on the all-0 input, since all losses are nonnegative. Accepting only these outcomes suffices. Extra accepted outcomes can only raise the acceptance operator in positive semidefinite order.

Use two mutually orthogonal word spaces in the internal tensor product.

* One tag. Label 1 occurs at input $i$, all other labels are 0. The dimension is $N$.
* Two tags. Labels 1 and 2 occur at inputs $i$ and $j\ne i$ respectively. The dimension is $m=N(N-1)$.

In each space the symmetric line is the uniform superposition. Let $T_1(U),T_2(U)$ be the traces of minimal acceptance compressed to the orthogonal complements of these lines within the respective spaces. If a randomized test has error $\delta$, then
$$
 \mathbb E T_1\le(N-1)\delta,\qquad
 \mathbb E T_2\le(m-1)\delta .
$$
Tags here are a tool to analyze the measurement. Resolving them in an amplitude calculation, then summing probabilities, gives precisely the unresolved experiment.

## 2. One tag forces nearly flat rows

Write $c_i(b)$ for the all-0 amplitude with input $i$ omitted, and $c_{ij}(b)$ with both $i,j$ omitted. Invalid occupations give zero. For one tag exiting at row $r$ with total output $s$ the row vector of amplitudes is
$$
 X_i=U_{ri}c_i(s-e_r),\qquad \sum_i X_i=\sqrt{s_r}\,c_s .
$$
The identity follows by annihilating one photon in output mode $r$ of the all-0 experiment. The contribution to $T_1$ at $s\in\mathcal A_U$ and row $r$ is the squared distance of this vector to the constant vectors.

For fixed $r$, regarding $X_i$ as columns indexed by all $s$, they are orthogonal with squared norms $p_{ri}=|U_{ri}|^2$. This follows by unitarity for the distinct missing-input states. Their sum $v$ has norm one and vanishes off $\mathcal A_U$. Hence $\langle v,X_i-v/N\rangle=p_{ri}-1/N$ and Cauchy–Schwarz on the accepted set yields
$$
 T_1\ge\sum_{ri}(p_{ri}-1/N)^2
       =\sum_r\alpha_r-1,\qquad \alpha_r=\sum_i p_{ri}^2 .
$$

## 3. Two different tags force leakage

For $r\ne t$ use the vector over ordered input pairs
$$
 Y_{ij}=U_{ri}U_{tj}c_{ij}(s-e_r-e_t),\qquad
 \sum_{i\ne j}Y_{ij}=\sqrt{s_r s_t}\,c_s .
$$
This time annihilate in both modes. The squared distance to the constant vector at the row mean $\gamma=\sqrt{s_r s_t}c_s/m$ contributes to $T_2$ for accepted $s$. Contributions with both tags exiting at the same port can be dropped for a lower bound.

For $i<j$ put $x=U_{ri}U_{tj}$, $y=U_{rj}U_{ti}$,
$$
 q_{ij}=|x|^2+|y|^2,\qquad W_{ij}=|x-y|^2 .
$$
The pair $(Y_{ij},Y_{ji})$ lies in the complex span of $(x,y)$. Projecting $(\gamma,\gamma)$ onto this span gives a squared residual $|\gamma|^2 W_{ij}/q_{ij}$ when $q_{ij}>0$. Put the quotient equal to zero when $q_{ij}=0$ to retain a lower bound. Row orthogonality gives $\sum_{i<j}W_{ij}=1$ by Cauchy–Binet. In addition,
$$
 W_{ij}\le 2q_{ij},\qquad
 \sum_{i<j} q_{ij}^2\le 2\alpha_r\alpha_t,\qquad
 \sum_{i<j}\frac{W_{ij}}{q_{ij}}
 \ge\frac1{\sum_{i<j} W_{ij}q_{ij}}
 \ge\frac1{4\alpha_r\alpha_t}.
$$
The middle lower bound uses Cauchy–Schwarz with weights $W_{ij}$. The all-0 coincidence moment is
$$
 D_{rt}=\sum_s s_r s_t|c_s|^2
 =\sum_{i<j}|U_{ri}U_{tj}+U_{rj}U_{ti}|^2
 =1-2\sum_i p_{ri}p_{ti}.
$$
The first equality after the definition follows by taking norms after two annihilations. The last follows from row orthogonality, or by adding the sum with a minus sign inside each modulus. We conclude
$$
 T_2\ \ge\ \frac1{m^2}\sum_{r\ne t}D_{rt}
                   \sum_{i<j}\frac{W_{ij}}{q_{ij}}. \tag{1}
$$

If $T_1<1/4$, at least $3N/4$ rows have $\alpha_r\le2/N$ by §2 and $\alpha_r\ge1/N$. For $N\ge8$ they give at least $N^2/3$ ordered distinct pairs with $D_{rt}\ge1-4/N\ge1/2$ and $\sum W/q\ge N^2/16$. Therefore $T_1+T_2\ge1/96$ for every $U$. Averaging proves the stated finite lower bound.

For the asymptotic refinement consider any sequence of tests with $N^2\delta$ bounded. Otherwise pass to a bounded subsequence when testing a finite lower limit. Sample $U$ by the test and a uniform ordered pair of distinct rows. Then
$$
 \mathbb E (N\alpha_r-1)=\mathbb E\left(\sum_r\alpha_r-1\right)
 \le(N-1)\delta\to0,
$$
and the same holds for $t$. Thus in probability $D_{rt}\to1$ and both probability rows $p_r,p_t$ differ from the uniform row $u$ by $o(N^{-1/2})$ in Euclidean norm. Consequently
$$
 \|q-2\mathbf1/N^2\|_2=o(1/N),\quad \|W\|_2=O(1/N)
$$
in probability over the sampled network and row pair. Indeed $q$ is the restriction to $i<j$ of $p_r\otimes p_t+p_t\otimes p_r$. Expand around $u$ and use $\|u\|_2=N^{-1/2}$, then $W\le2q$. Since $\sum W=1$, this gives $N^2\sum Wq\to2$ in probability. Equation (1) implies
$$
 \mathbb E T_2\ge
 \frac{N^2}{m}\,\mathbb E\left[\frac{D_{rt}}{N^2\sum Wq}\right].
$$
The nonnegative random variable in brackets converges in probability to $1/2$, so the lower limit of its expectation is at least $1/2$ by restricting to values above $1/2-\epsilon$. Using §1, and taking errors within $N^{-3}$ of the infimum, proves $\liminf N^2\beta_N\ge1/2$. This part works for arbitrary growing $N$.

### A support identity in the exactly flat case

Assume all $p_{ri}=1/N$. For each occupation $b$ of $N-2$ photons let $R_b$ be the symmetric matrix with zero diagonal and off-diagonal entries $c_{ij}(b)$, and let $B_b=UR_bU^\mathsf T$. Write $k_b$ for the number of nonzero ordered entries of $B_b$. Two annihilations show that $(B_b)_{rt}$ is $c_{b+e_r+e_t}$ times $\sqrt{(b_r+1)(b_t+1)}$ for distinct indices and $\sqrt{(b_r+1)(b_r+2)}$ on the diagonal. Thus precisely these $k_b$ tag output pairs are accepted at this $b$. Flatness gives
$$
 1+T_2=\frac1{N^2}\sum_b k_b\|B_b\|_F^2,\qquad
 \sum_b\|B_b\|_F^2=m .
$$
Indeed for each accepted pair of tag outputs, including equal outputs, the sum of probabilities over input pairs is $\|R_b\|_F^2/N^2$, and congruence by $U$ preserves the Frobenius norm. The extra 1 comes from the accepted symmetric line. A lower bound proportional to $N$ on this weighted average support would improve the order for flat networks.

## 4. Averaging over input permutations

The acceptance operator $E$ commutes with the common internal $U(3)$ action, since both network and readout are blind to internal modes. Applying a uniformly random input permutation replaces $E$ by its permutation average, which cannot raise the worst error. By Schur–Weyl duality the average acts by a scalar $e_\lambda$ on each summand
$$
 V_\lambda^{U(3)}\otimes V_\lambda^{S_N},
 \qquad \lambda_1\ge\lambda_2\ge\lambda_3\ge0,\qquad \sum_i\lambda_i=N.
$$
Write $f_\lambda=\dim V_\lambda^{S_N}$. The error after averaging is the maximum $e_\lambda$ excluding $(N,0,0)$.

For a triple $h$ summing to $N$, let $t(h)$ be the trace on words with those three label counts, or zero for any negative count. Permutations of entries of $h$ give the same trace, and averaging the input order preserves this trace. For clarity, here is a way to compute every eigenvalue from those traces. The trace of the averaged operator times $\operatorname{diag}(x_1,x_2,x_3)^{\otimes N}$ equals
$$
 \sum_h t(h)x^h=\sum_\lambda f_\lambda e_\lambda s_\lambda(x)
$$
with Schur character $s_\lambda$. Multiply by $\det(x_i^{3-j})_{i,j=1}^3$. The Schur alternant formula on the right gives determinants $\det(x_i^{\lambda_j+3-j})$. Extracting the coefficient of $x^{\lambda+(2,1,0)}$ isolates a single summand since the exponents are strictly decreasing. Hence
$$
 f_\lambda e_\lambda=\sum_{\pi\in S_3}\operatorname{sgn}(\pi)\,
 t\big((\lambda_i-i+\pi(i))_{i=1}^3\big). \tag{2}
$$
Taking $t(h)=N!/\prod h_i!$ for nonnegative entries gives $f_\lambda$ by the identity operator.

## 5. Fourier test at a prime number of ports

Take an odd prime $N$ and apply the normalized Fourier matrix on ports indexed modulo $N$. Accept when $\sum_r r s_r=0\bmod N$. The Fourier transformation diagonalizes cyclic translation of spatial inputs. The accepted outputs constitute the eigenvalue-one subspace of that translation after the basis change, because the phases acquired by individual photons multiply. On one photon per input, cyclic spatial translation permutes the internal word positions. Thus the effect equals the average of the powers of the cyclic permutation. This is the usual cyclic projector measured in Protocol 1 of [Robbio et al.](https://arxiv.org/abs/2609.37620).

In this prime case the acceptance set is minimal. For an output list $r_1,\ldots,r_N$ the all-0 amplitude is proportional to
$$
 \sum_{\pi}\zeta^{\sum_i r_i\pi(i)},\qquad \zeta=e^{2\pi i/N},
$$
where $\pi$ ranges over assignments of all input ports to the list. When $\sum_i r_i=0\bmod N$, shifting all input labels by one preserves the exponent modulo $N$ and has orbits of size $N$. Each residue count is a multiple of $N$. If this sum vanished, the minimal polynomial $1+x+\cdots+x^{N-1}$ of $\zeta$ would force all residue counts to be equal. That would make $N!$ divisible by $N^2$, impossible for prime $N$. When the port sum is nonzero, cyclic shifts give cancellation.

Apply the uniform input permutation. For its eigenvalues, the identity power in the cyclic average contributes $1/N$ to every $e_\lambda$. Each nonidentity power fixes exactly the constant words. Its trace $t(h)$ is one at permutations of $(N,0,0)$ and zero elsewhere. In (2) this gives $1,-1,1$ respectively for $(N,0,0),(N-1,1,0),(N-2,1,1)$ and zero otherwise. Indeed only the first slot can produce $N$ for an ordered partition at $N\ge3$, and the other two entries must vanish. The dimensions of these three sectors on the permutation side are $1,N-1,(N-1)(N-2)/2$. Therefore the eigenvalues are respectively
$$
 1,\quad 0,\quad 1/(N-2)
$$
and $1/N$ on every remaining sector. This proves the upper bound, including the degenerate value one at $N=3$.

## 6. Rigidity under perfect rejection in the one-tag complement

Fix an odd prime $N$. Assume a one-sided test has zero acceptance on the orthogonal complement of the uniform vector within the one-tag space. This is equivalent to the mean acceptance over *basis* one-tag inputs being exactly $1/N$, since the symmetric line passes with certainty. Then $T_1=0$ for almost every sampled network. Fix one such network.

By §2 its entries have modulus $1/\sqrt N$. For every accepted occupation in $\mathcal A_U$, every resolved row vector $X$ is constant over $i$. Consider rows $r\ne a$ and a length $N-1$ occupation $b$ with $N-2$ in $r$ and one in $a$. Up to a common nonzero factor,
$$
 c_i(b)\ \propto\ \frac1{U_{ri}}\sum_{j\ne i}\frac{U_{aj}}{U_{rj}}
 =-\frac{U_{ai}}{U_{ri}^2}.
$$
This follows by summing the choices of photon exiting at $a$ and using orthogonality and flatness. The vector is nonzero, so some row $t$ has $\sum_i U_{ti}c_i(b)\ne0$. The annihilation identity makes $b+e_t$ accepted. The constant-vector condition there implies $U_{ti}$ is proportional to $U_{ri}^2/U_{ai}$ across $i$.

Multiply columns and rows by phases so the first row and column are constant, then scale by $\sqrt N$. The set of rows $H$ now lies in the componentwise unit circle group and contains the identity. For any $x,y\in H$ the preceding calculation gives $x^2/y\in H$ with no phase ambiguity by the first column. The rule also holds for $x=y$. Thus inversion and multiplication by each $x^2$ permute $H$. At least one $x^2$ is nontrivial, since distinct sign rows cannot be orthogonal in odd length. Its translation acts freely in cycles of the same order, which must divide $|H|=N$. Primality forces order $N$, so $H$ is the cyclic subgroup it generates. The generator's entries are $N$th roots of unity and are distinct by column orthogonality. The matrix is Fourier up to row and column phases and permutations.

Output relabeling preserves the minimal effect, column permutations conjugate it by input relabeling, and the phase factors leave all count probabilities unchanged. Uniformly permuting the inputs of the whole test therefore gives at least the Fourier average in operator order. Since this averaging cannot increase the error, $1/(N-2)$ is optimal under the extra one-tag requirement. The unrestricted question allows small nonzero acceptance on that complement. The exact condition used on very rare outcomes here does not follow from a small mean error.

## 7. An exact five-port improvement

For $N=5$ randomly permute the inputs and use one of two tests. With probability $3/4$ use the five-port Fourier test. With probability $1/4$ apply the normalized four-port Walsh matrix to the first four ports and leave the last port alone. On the four ports indexed by $\mathbb Z_2^2$ accept when the group sum of the occupied output labels counted with multiplicity is zero. This is the invariant projector for translations of the four ports by the same diagonalization as in §5. Its trace on each count space is the mean number of fixed words, from one identity and three double transpositions with one fixed point. The latter number is the coefficient of $x^h$ in
$$
 (x_1^2+x_2^2+x_3^2)^2(x_1+x_2+x_3).
$$
Using (2) gives the following exact eigenvalues after random input permutation.

| Partition | $f_\lambda$ | Fourier | Walsh and bypass | Mixture |
|---|---:|---:|---:|---:|
| 5 | 1 | 1 | 1 | 1 |
| 41 | 4 | 0 | 1/4 | 1/16 |
| 32 | 5 | 1/5 | 2/5 | 1/4 |
| 311 | 6 | 1/3 | 0 | 1/4 |
| 221 | 5 | 1/5 | 2/5 | 1/4 |

The mixture trades some one-tag rejection for better worst-case performance. The exact checker independently obtains the Walsh column from optical amplitudes with the minimal acceptance rule. In fact this is the same rule on reachable occupations. With the four Walsh rows ordered as in the code, the product of the four unnormalized output linear forms is
$$
 \sum_i x_i^4-2\sum_{i<j}x_i^2x_j^2+8 x_1x_2x_3x_4 .
$$
These are precisely the four-port occupations with zero group sum. The fifth port always contains one photon. The improvement at five ports gives no asymptotic conclusion.
