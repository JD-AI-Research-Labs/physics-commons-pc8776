# Why the tests are sound and complete

Use the [definitions and constants of the tests](README.md). We give both bounds for all three media. In particular we do not need a rate in any shape theorem.

## 1. Inputs and notation

Write $T_D(x,y)$ for the unrestricted passage time with original weights. Use $|x|=\|x\|_\infty$. We use [Ahlberg, Damron and Sidoravicius (ADS), Theorems 1.1, 1.2 and 1.5](https://arxiv.org/pdf/1311.4058#page=3). These give almost sure and mean convergence on the axis, the uniform shape estimate and $0<v_I\le\min(v_-,v_+)$. The homogeneous case is included by taking equal laws. The homogeneous time norm $\mu$ with axial value $v$ satisfies
$$
v|x|\le\mu(x)\le 2v|x|.
$$
The lower bound follows by averaging with the reflection in a coordinate axis, the upper by the triangle inequality. These statements use the moment and zero-mass hypotheses in the README.

For common comparisons couple all weights by quantiles of independent uniform variables, as in [ADS, equation (2.4)](https://arxiv.org/pdf/1311.4058#page=7). Use the homogeneous fast and slow laws with cumulative distribution functions (CDFs) $\max(F_-,F_+)$ and $\min(F_-,F_+)$, respectively. Their edge times bound every time from below and above. Both satisfy the hypotheses. Indeed the fourth power of the slow tail is at most the sum of the fourth powers of the original tails, and the zero-mass bound is unchanged. Write $v_f>0$ and $v_s<\infty$ for their axial constants.

## 2. Soundness of the lower test

Colour the cells by their two indices modulo $2k+1$. There are $Q=(2k+1)^2$ colours. Boxes for distinct cells of a common colour have disjoint edges. Call a cell fast if its event in the lower test occurs. A specified set of $j$ distinct cells is all fast with probability at most $p^{j/Q}$, by retaining a largest colour class.

Given a finite path from 0 to $Ne_2$, start with the cell containing 0. Take the **last** visit to this cell, and from there follow the path until it first hits the boundary of the box centred at the cell's anchor $z\ell$. If it does not reach that boundary, stop. Otherwise record this segment and use the cell containing its terminal point as the next cell. Repeat. The recorded segments are disjoint in path time except possibly for shared endpoints. The cells used are distinct, since the path after the last visit avoids that cell. Taking floor coordinates, each anchor increment divided by $\ell$ has maximum norm exactly $k$, hence has at most $8k$ possibilities. The final unrecorded displacement from the last anchor is at most $k\ell$. Thus the number $m$ of complete segments satisfies
$$
m\ge N/(k\ell)-1.
$$
Skipped portions have nonnegative cost.

The probability that some such sequence of $m$ distinct departure cells contains at least $m/h$ fast ones is at most
$$
(8k)^m 2^m p^{m/(hQ)}.
$$
This sums over possible sequences and subsets of marked indices. No independence is assumed for adaptively chosen cells. The strict test inequality makes the bound summable in $m$. Almost surely, for all sufficiently large $m$, every sequence has at least $(1-1/h)m$ nonfast cells. Each contributes more than $ak\ell$ in the original metric since rounding was downward. Taking the infimum over paths, dividing by $N$ and passing to the limit proves $v_D\ge L$.

## 3. Sharpness of the lower tests

We record a uniform one-sided estimate. For fixed $H<\infty$ and $\epsilon>0$, with probability tending to one as $\ell\to\infty$,
$$
T_D(x,y)\ge v_D |x-y|-\epsilon\ell
\quad\text{for all } |x|,|y|\le H\ell. \tag{1}
$$

In a homogeneous medium choose a finite mesh of starting points with spacing at most $\delta\ell$, rounded to vertices. At each mesh point $z$ the homogeneous shape theorem gives
$$
|T_D(z,y)-\mu(y-z)|\le \eta\ell
$$
simultaneously for all the indicated targets, with probability tending to one. Indeed for any translated origin the maximal error on a fixed multiple of the growing box is $o(\ell)$ in probability, by stationarity and the shape theorem, including the bounded distances. The mesh size is bounded independently of $\ell$. Compare $x$ to a mesh point within $2\delta\ell$ using the triangle inequality. With $\delta,\eta$ sufficiently small this proves (1).

In $I$ we first have (1) for pairs on the axis. Repeat the mesh argument on the axis using vertical stationarity and the two axial limits from a single origin. To handle a general path confined to one side without touching the axis, use the corresponding homogeneous bound in the quantile coupling. Otherwise split at its first and last axis contacts. The initial and final parts each have homogeneous weights up to the contact, with empty parts allowed. The middle part costs at least the interface distance between its axis endpoints. In applying the three bounds use tolerance $\epsilon/3$ and $v_\pm\ge v_I$, then use the triangle inequality for $|\cdot|$.

For this splitting we may restrict attention to paths inside a fixed larger box. Indeed any path leaving the box of radius $H'\ell$ must cost at least
$$
\inf_{|w|=\lceil H'\ell\rceil} T_f(0,w)-\sup_{|x|\le H\ell}T_f(0,x)
\ge [v_f(H'-2H)-o(1)]\ell
$$
with probability tending to one, by the fast shape theorem. Choose $H'$ large enough to beat $2H v_D$. This proves (1) for all paths, including excursions far along the interface.

Fix $a<v_D$, $a>0$, and choose $k$ so large that $v_D(k-1)>ak$. The initial cell and the boundary are at least $(k-1)\ell$ apart. The finitely many representative boxes fit in a fixed multiple of $\ell$, so (1) with a small enough error rules out every unrounded fast event with probability tending to one. Choose $\ell$ large enough for the strict probability test for any fixed $h$. For a fixed finite box the lower-rounded times converge to the true times, and the fastest crossing is a minimum over finitely many simple paths. The probability of a rounded fast event has upper limit at most that of the unrounded event with the same weak inequality. Thus some finite $b$ works. Taking $a$ rational arbitrarily close to $v_D$ and $h$ arbitrarily large proves lower sharpness.

## 4. Soundness of the upper test

Use the coarse grid of spacing $n$, identified with $\mathbb Z^2$. Two coarse sites are star-neighbours if their maximum distance is one, and ordinary neighbours if their Manhattan distance is one. Call a site bad if it is not good. By the same colouring argument, now modulo $2R+1$, any specified $j$ distinct sites are all bad with probability at most $r^j$.

A star-connected set of $j$ sites containing a fixed site has at most $64^{j-1}$ possibilities. Traverse a spanning tree out and back from that site, with eight choices for each of $2(j-1)$ steps. Consequently every bad star-component is finite almost surely, since an infinite one contains connected subsets of every size. Write $K_z$ for the bad component containing $z$, empty at a good site. We have
$$
\mathbb E |K_z|\le\sum_{j\ge1} j x^j=A,\qquad
\Pr(z\text{ in the bounding rectangle of any bad component})
\le\sum_{j\ge1}j^2 x^j=B.
$$
For the second bound count shapes up to translation by fixing their lexicographic first vertex at the origin. A connected $j$-site shape has at most $j$ sites along each bounding interval, giving at most $j^2$ placements with the stated property.

**Detour fact.** For a finite bad star-component $K$, two ordinary neighbours of $K$ accessible from infinity by ordinary paths avoiding $K$ can be joined through good sites by at most $8|K|$ ordinary steps. Here and below the size of a set is its cardinality. To see the fact, place closed squares of radius $3/4$ at sites of $K$. Their interiors have connected union by star-connectivity. The outer boundary is a rectilinear polygon. Indeed the sides are on quarter-integer lines and opposite sides of different squares cannot merely touch since their centres are integral. Thus there are no point contacts that could pinch a boundary walk. An ordinary lattice path avoiding $K$ stays outside the squares since each unit grid edge has distance at least one from every other lattice site. From either specified neighbour take one step towards $K$ and stop at first contact, on the outer boundary. Rounding this contact to the nearest lattice point gives back that neighbour. Traverse the outer polygon between the contacts and round to nearest lattice points. Changes are ordinary steps since the sides lie on quarter-integer lines and never pass through a half-integer grid corner. Every rounded point is outside $K$ but within star-distance one of it, hence good. Removing loops leaves at most $8|K|$ steps.

Start with the straight coarse walk of $m$ upward steps from 0 to $me_2$. With probability at least $1-2B$ both endpoints avoid all bad bounding rectangles. On this event eliminate each bad component met by the walk, replacing from just before its first visit through just after its last visit by the good detour. The two neighbours are accessible from infinity since the walk from each endpoint up to the corresponding contact avoids that component, and both endpoints are outside its bounding rectangle. This works even if the projections of components overlap. A detour introduces no bad site. The total number of inserted steps is at most
$$
8\sum_{i=0}^m |K_{ie_2}|.
$$
With probability at least $3/4$ the sum is at most $4(m+1)A$ by Markov's inequality. Both requirements therefore hold with probability greater than $1/2$ uniformly in $m$.

Each retained original step costs less than $un$, and each detour step less than $Cn$, using the paths certified at their good departure sites. Paths concatenate regardless of overlaps. Rounding upwards thus gives
$$
T_D(0,mne_2)\le n[m\,u+32C(m+1)A]
$$
on the joint event. Convergence in probability to the deterministic axial constant after division by $mn$ proves $v_D\le U$.

## 5. Sharpness of the upper tests

Choose rational $u>v_D$ and $C>\max(u,v_s)$. Choose $R$ with $Rv_f>C$. At every representative centre the four unrounded connections of cost less than $Cn$ exist with probability tending to one by the common slow comparison. At an axis centre the upward connection of cost less than $un$ exists with probability tending to one by the axial limit. Any path from the centre reaching the box boundary costs more than $Cn$ with probability tending to one by the common fast comparison and its uniform shape theorem. Hence the required cheap paths can be taken inside the test boxes. There are finitely many types at this fixed $R$. Given an arbitrarily small rational $r$ satisfying the deterministic requirements, choose $n$ sufficiently large. The strict unrounded successes persist under fine enough upward rounding on each finite realization with finite weights. Thus some $b$ gives the required test. Sending $r$ to zero and taking $u$ down to $v_D$ proves upper sharpness.

## 6. Continuity

The proof also works with the original finite-box probabilities, without rounding. A lower test bounds the probability of a closed event, since the minimum of finitely many simple path costs is continuous. An upper test likewise bounds a closed failure event, by its strict definition of success. Under weak convergence of the two laws, finite products converge weakly, so the upper limit of each such failure or fast-crossing probability is at most its value at the limit pair. Hence any strict test at the limit persists along the sequence. Arbitrarily close upper and lower bounds prove continuity within the class. No convergence of moments was used.
