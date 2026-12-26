# Why incomparability alone does not decide the question

The [order comparison of ADS, Theorem 1.5](https://arxiv.org/pdf/1311.4058#page=5) precludes strict enhancement when the laws are ordered by expectations of increasing concave functions. Here is a different obstruction and a pair of explicit outcomes. We keep the convention that the axis uses the plus law.

## A replacement bound

Let $Z_0,\dots,Z_3$ be independent draws from $F_-$. If
$$
c=\mathbb E\min(Z_0,Z_1+Z_2+Z_3)
\ \le\ \operatorname{ess\,inf} F_+ ,
$$
then $v_I=v_-$. Here the right side is the lower endpoint of the plus distribution.

Indeed, in an axis-to-axis finite box choose a minimum-time simple path in the mixed environment, with fixed tie breaking. Keep the minus edges and resample **all** plus edges with independent minus times. The result on the whole plane is a homogeneous minus environment. Each former plus edge can be replaced either directly or via the other three edges of a unit square entirely in the closed right half-plane. This includes vertical axis edges. The cheaper route costs $c$ in conditional expectation given the entire original environment. Correlation between routes causes no problem, since their total cost is an upper bound and expectation is additive. Detours may leave the box.

Thus the expected unrestricted homogeneous minus distance is at most the expected boxed mixed distance. Let the box increase for fixed endpoints. The boxed distances decrease to the unrestricted distance and are integrably dominated from a sufficiently large box onward. For example, take four fixed edge-disjoint routes, the direct axis segment, the two parallels one unit away with end connectors, and an outer route leaving downwards and returning from above via a column two units away. If the longest route has length $l$, the tail at $t$ of the minimum of their costs is at most $l^4(1-F_s(t/l))^4$, by independence and the union bound, where $F_s=\min(F_-,F_+)$. This is integrable by the assumed moment. Divide by the separation and use axial mean convergence to obtain $v_-\le v_I$. The reverse bound is ADS Theorem 1.5.

## Two rational examples

Let $F_+$ give equal probabilities to 4 and $4001/1000$, and let $F_-$ assign probability $p$ to 1 and $1-p$ to 1000. At both $p=1/10$ and $p=99/100$ the ordinary minus mean exceeds the plus mean, while the mean truncated at 4 is smaller on the minus side. The two increasing concave functions $t$ and $\min(t,4)$ thus give opposite comparisons.

**No pyramid at $p=99/100$.** With $q=1-p$,
$$
c\le p+q(3+3000q)=1.32<4.
$$
This uses the direct route when it costs 1. Otherwise use the detour when all three of its edges cost 1, and bound the cost by 1000 on the remaining event of conditional probability at most $3q$. The replacement bound applies.

**Pyramid at $p=1/10$.** The homogeneous minus time constant is at least 5. A simple path of length $j$ costing at most $5j$ must have more than $9j/10$ cheap edges. For each fixed path the probability is at most $2^j p^{9j/10}$. There are at most $4\cdot3^{j-1}$ such paths to try from 0. Since $6p^{9/10}<1$, almost surely all sufficiently long simple paths cost more than five per step. Loop removal gives the claimed lower bound. The plus constant is at least 4.

For each upward unit step on the axis take the three-edge detour just to its left when all three edges cost 1. Otherwise use the axis edge. The expected time per step, including possible repetitions, is
$$
3p^3+(1-p^3)\frac{8001}{2000}
=\frac{7998999}{2000000}=3.9994995<4.
$$
Concatenation and mean convergence give the strict result. The detour events need not be independent between steps.

All strict comparisons used in the two examples persist under sufficiently small changes of their probabilities, with supports fixed.
