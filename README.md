# Finite tests for a pyramid in two-medium first-passage percolation

**Partial result for [PC-8776](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8776).** [Auffinger, Damron and Hanson, Question 38](https://arxiv.org/pdf/1511.03262#page=142) remains open. Under the same moment and zero-mass assumptions below, [Feng-Yuan Kuang, #9122](https://github.com/OpenRSI-Foundation/physics-commons/issues/9122), opened before our submission, already proves that a pyramid occurs if and only if one of a specified countable family of finite-volume tests succeeds. [That proof](https://github.com/fykuang02/open-problem/blob/12d8802b097d2cd12bb3b595685f219cc8fe3904/problems/PC-8776/README.md) uses three product integrals.

Here each test uses strict polynomial inequalities involving only finitely many cumulative distribution function (CDF) values at rational arguments. The bounds approximate all three vertical time constants from both sides. We prove their **joint weak continuity** within the stated class and give a [local replacement bound](examples.md) excluding enhancement in some cases even for incomparable laws. Two examples on the same supports have opposite outcomes.

**Scope of the certificates.** Our family is countable and has no a priori bound on test size. A successful test gives a strictly positive lower bound on the gap. If one algorithm approximates the two CDFs at any given rational argument to any requested precision, the search terminates for every strictly enhanced pair. It need not terminate on equality. There is no general certificate of non-enhancement here, and these tests do not identify which structural properties of the laws produce a pyramid.

## Model

Use the square grid. Independent nonnegative edge times have law $F_-$ if at least one endpoint has strictly negative first coordinate, and $F_+$ otherwise. The vertical axis thus has the plus law. Write $I$ for this medium and $-,+$ for the two homogeneous media. For each law assume mass at zero strictly below $1/2$ and finite second moment of the minimum of four independent draws. Let $v_D$ denote **time per unit vertical displacement**, for $D=I,-,+$. The speed is $1/v_D$. The requested inequality is
$$
v_I<\min(v_-,v_+).
$$
The criterion itself does not use any of these constants as inputs.

## Tests on the laws

All boxes are closed lattice squares in the maximum norm, and paths in a box use only its induced edges. In each test choose a positive integer $b$. Replace a time in $((j-1)/b,j/b]$, $1\le j\le b^2$, by the lower endpoint in a **lower** test and the upper endpoint in an **upper** test. Zero stays zero. Above $b$ use $b$ in a lower test and infinity in an upper test. Each rounded law uses only $F(0),F(1/b),\ldots,F(b)$. Infinity deletes that edge.

For each fixed box type the event probability is a polynomial in the indicated CDF values. For every assignment of bins to the box edges, include the product of its bin probabilities if the indicated event holds. The path problems deciding inclusion have rational costs. For a test with more than one type of box use the largest event probability, so a strict upper bound must hold for each type.

### Lower test for a medium $D$

1. Choose integers $k,h\ge2$, $\ell\ge1$ and rational $a>0$. Use boxes of radius $k\ell$ centred at $z\ell$, $z\in\mathbb Z^2$.
2. Let $p$ be the maximum probability that a path from any vertex in $z\ell+\{0,\ldots,\ell-1\}^2$ to the box boundary has lower-rounded time **at most** $ak\ell$. In a homogeneous medium there is just one box type. In $I$ use $z_2=0$ and $-k-1\le z_1\le k+1$, which includes both homogeneous extremes.
3. If
$$
p < (16k)^{-h(2k+1)^2},
$$
report $L=a(1-1/h)$.

### Upper test for a medium $D$

1. Choose integers $R\ge2$, $n\ge1$, rational $0<u<C$ and rational $0<r<1/64$. Use boxes of radius $Rn$ centred at $zn$, $z\in\mathbb Z^2$.
2. The centre is good when each of its four neighbours on the grid of spacing $n$ can be reached from it inside the box at upper-rounded time **less than** $Cn$. When $z_1=0$ require also that its upper neighbour can be reached at time **less than** $un$. Let $p$ be the largest failure probability. Use $z_2=0$ and $-R-1\le z_1\le R+1$.
3. Set
$$
x=64r,\qquad A=\frac{x}{(1-x)^2},\qquad B=\frac{x(1+x)}{(1-x)^3}.
$$
If
$$
p<r^{(2R+1)^2}\quad\text{and}\quad B<1/8,
$$
report $U=u+32CA$.

### Certificate of strict enhancement

Take one successful upper test in $I$ and one successful lower test in each homogeneous medium, allowing separate parameters. The condition on the laws is that **there exist such tests with**
$$
U_I<\min(L_-,L_+).
$$

[Proof](proof.md). Each lower output is at most the corresponding time constant and each upper output at least that constant. They approach it arbitrarily closely. Dovetailing the tests, or enumerating all parameter tuples in order of total description length, therefore gives the stated criterion. The margin $\min(L_-,L_+)-U_I$ certifies a time advantage. For finite rational supports and rational probabilities these comparisons can all be made exactly. With uniformly computable rational-argument CDF values one can instead certify a strict comparison by refining error intervals in parallel. To approximate any one constant within a requested tolerance search for a pair of its own bounds closer than that tolerance.

## Two examples with the same supports

[Explicit calculations](examples.md) also show why failure of the increasing concave order comparison does not characterize the effect. Use the same plus law in both rows, equally likely $4$ and $4.001$. The minus law takes values $1$ and $1000$.

| Probability of the value 1 | Increasing concave order | Pyramid |
|---|---|---|
| $1/10$ | Incomparable | Yes, $v_I\le3.9994995$ and both homogeneous constants are at least 4 |
| $99/100$ | Incomparable | No, $v_I=v_-$ by a local replacement bound |

Both conclusions hold on open ranges of the probabilities on these supports. The proof of the criterion also gives joint weak continuity of the three constants within the stated class, without a uniform moment bound.

## Verification and authorship

[Research and audit record](log.md). Expert review is required. Run the finite checks with Python 3.11 and its standard library.

~~~sh
python3.11 -IB -W error verify.py
~~~

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
