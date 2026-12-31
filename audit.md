# Independent checks and limits

The note concerns the worst probability of accepting a state with zero symmetric weight. The internal states may be coherently correlated. An ordinary input with one photon given a different label still has symmetric weight $1/N$, so it is outside this false-acceptance promise.

## Optical normalization

For two different labels detected at the same port, their creation operators refer to different modes. There is no extra factor of two in their joint probability at a fixed occupation of the remaining photons. By contrast, annihilating twice in the all-0 state gives the factor $\sqrt{s_r(s_r-1)}$ in the amplitude. This is why the support formula treats diagonal entries separately. For different output ports, adding and subtracting the two assignments gives the coincidence and determinant weights. They sum over unordered input pairs to $2(1-\sum_i p_{ri}p_{ti})$. The determinant sum alone is one. As checks, the identity network has unit coincidence moment in each pair of distinct ports, while a balanced two-port splitter has zero coincidence for the identical input.

The trace estimates on the orthogonal complement do not assume that the two chosen subspaces contain all nonsymmetric states. An upper bound on the worst error bounds each compressed trace divided by its dimension. Both compressions omit one accepted symmetric line. Their dimensions sum to $N^2-2$.

## Prime and few-port checks

For the prime Fourier test, an alternative to character extraction on the one-tag and two-tag spaces is to count cyclic orbits on the input labels. There is one orbit on single positions and $N-1$ on ordered pairs of distinct positions. Subtracting the symmetric lines gives $T_1=0$ and $T_2=N-2$. The two-tag space has one sector of type $(N-2,1,1)$ and one of type $(N-2,2)$ for $N\ge5$, in addition to two standard copies and a symmetric line. The reported eigenvalues give the same trace since
$$
 \frac{(N-1)(N-2)}{2(N-2)}+\frac{N(N-3)}{2N}=N-2 .
$$
The support identity independently gives this value because each residual occupation has exactly $N$ ordered completions satisfying the Fourier sum rule. At $N=3$ the totally antisymmetric internal line passes the cyclic test. This is consistent with the unit error given by $1/(N-2)$ at that endpoint.

For the five-port example, the sector labels in descending order are $5,41,32,311,221$. Counting fixed words on the corresponding label-count spaces gives traces $(1,1,2,4,6)$ for the cycle and $(1,2,4,5,9)$ for the four-port translations with one bypass. The two double pairs of a nonidentity translation and its one fixed point give respectively $(1,1,2,0,2)$ fixed words for those counts. The code obtains the Walsh eigenvalues instead from exact coherent output amplitudes within each internal label. The two routes agree. The mixing weight $3/4$ equalizes the $311$ and $32$ errors because $x/3=(2-x)/5$ at that value.

The checker rejects empty input, a nonsquare array, duplicate rows, a wrong row norm and a floating-point entry. It checks normalization for every computed input subset. It evaluates the minimal acceptance rule directly, without a supplied list of allegedly suppressed outcomes.

## Scope

The trace lower bound only uses two small internal sectors. The spectrum calculation for a uniformly relabeled test covers *every* internal state with three modes. The same Fourier bound need not hold if the number of internal modes grows with $N$. Neither bound covers extra spatial modes, ancillary photons, feed-forward or repeated trials. The exact one-tag rigidity argument does not control perturbations of rare events. The five-port example supplies no infinite sequence.

The literature search included [Robbio et al.](https://arxiv.org/abs/2609.37620), [Stanisic and Turner](https://arxiv.org/abs/1806.01236), [Sanz et al.](https://arxiv.org/abs/2601.10289) and the preparation witnesses studied by [Schadow et al.](https://arxiv.org/abs/2602.12269). In particular, a signed estimator of a symmetric weight and a one-sided binary measurement have different constraints. The screen did not identify a result deciding the stated minimax rate. It is not exhaustive.
