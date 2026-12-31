# Single-trial photon symmetry tests

See [proof.md](proof.md) for the analytic results and [audit.md](audit.md) for checks and limitations. The following command uses the Python 3.9+ standard library.

```sh
python3 -B check.py
```

Compare with [output.txt](output.txt). For each partition of five the columns are the partition, permutation dimension, Fourier eigenvalue, Walsh-with-bypass eigenvalue and eigenvalue of the 3-to-1 mixture. The benchmark should give worst errors $1/3,2/5,1/4$ respectively.

## Other tests

```sh
python3 -B check.py matrix.json
```

The file must contain a square JSON array $M$ of integer rows with $MM^\mathsf T=DI$ for a common $D>0$, of size at least three. The code evaluates $U=M/\sqrt D$ after a uniform private permutation of the inputs, accepting exactly the outputs that occur for identical photons. It reports exact eigenvalues on all sectors and the worst error. For example the following three-port network does no mixing and has error one.

```json
[[1,0,0],[0,1,0],[0,0,1]]
```

For a set $I$ of inputs carrying one internal label, the code expands
$$
 \prod_{i\in I}\sum_r M_{ri}x_r .
$$
At monomial $x^s$ with coefficient $v_s$, the probability is $v_s^2\prod_r s_r!/D^{|I|}$ by creation-operator normalization. The program checks the sum of numerators. For a basis word it multiplies these probabilities for the three labels and adds the counts before testing acceptance. Summing over words with prescribed multiplicities gives the trace needed in §4, even for testing against coherent superpositions. Permutation averaging is essential to the inference from these traces to eigenvalues. The Fourier column is computed separately by counting cyclic orbits of words for prime length.

The optical enumeration grows exponentially and is intended only for small cases. The checker does not cover arbitrary complex network entries or prove an asymptotic bound by finite tests.
