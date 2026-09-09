# Random Walks, Markov Chains, and Gambler's Ruin

Companion notes for **Applied Probability & Quantitative Reasoning**, taught by **Charaf Zguiouar** to graduate students at the Sorbonne School of Economics on **13 January 2026**.

These notes expand the derivations in the original slides. Work through each question before opening its solution.

## 1. Choose a state that contains the information you need

For a discrete-state process, the Markov property is

$$
\Pr(X_{n+1}=j\mid X_0=x_0,\ldots,X_n=i)
=\Pr(X_{n+1}=j\mid X_n=i),
$$

for histories with positive probability. The **conditional distribution** of the next state depends only on the current state. Successive positions need not be independent. Time homogeneity is an additional assumption: the transition probabilities do not depend on the time index.

For the random walk below, increments are independent and identically distributed, and the initial position is deterministic:

$$X_n=i+\sum_{k=1}^n Z_k,\qquad
\Pr(Z_k=1)=p,\quad\Pr(Z_k=-1)=q=1-p.$$

For example, knowing your current position is enough to predict the next position. To predict when you first obtain three consecutive sixes, the appropriate state is instead the current run length: 0, 1, 2, or 3.

**Checkpoint:** explain why “the last die result” alone is insufficient for the three-sixes problem.

## 2. Drift, dispersion, and reachable states

Since $Z_k^2=1$,

$$\mathbb E[Z_k]=p-q,\qquad
\operatorname{Var}(Z_k)=1-(p-q)^2=4pq.$$

Linearity of expectation and independence of the increments give

$$\mathbb E[X_n]=i+n(p-q),\qquad
\operatorname{Var}(X_n)=4npq.$$

If $X_0$ is random, add $\operatorname{Var}(X_0)$ only when $X_0$ is independent of the increments (otherwise covariance terms are needed). In a fair walk with deterministic start, the mean stays at $i$ but the standard deviation grows as $\sqrt n$.

If $U_n$ counts up-steps, then $U_n\sim\mathrm{Binomial}(n,p)$ and $X_n=i+2U_n-n$. Therefore

$$\Pr(X_n=j)=\binom{n}{(n+j-i)/2}
p^{(n+j-i)/2}q^{(n-j+i)/2},$$

provided $|j-i|\le n$ and $n+j-i$ is even; otherwise the probability is zero. Check reachability before applying the formula.

## 3. Absorption and the boundary conditions

Fix an integer $m\ge2$ and $0<p<1$. The game stops at

$$T=\inf\{n\ge0:X_n\in\{0,m\}\}.$$

At an interior state, move up with probability $p$ or down with probability $q$. Once at 0 or $m$, remain there. In particular, the stopped process no longer has IID increments after absorption.

Write $r_i=\Pr_i(X_T=0)$ and $d_i=\mathbb E_i[T]$. The boundaries are

$$r_0=1,\quad r_m=0,\qquad d_0=d_m=0.$$

Why is the finite game well behaved? From any interior state, a sequence of at most $m$ downward moves reaches 0. The chance of absorption within the next $m$ steps is at least $q^m>0$. Hence $\Pr(T>km)\le(1-q^m)^k$, implying almost-sure absorption and finite expected duration.

## 4. Derive the ruin probability

Conditioning on the first step gives

$$r_i=pr_{i+1}+qr_{i-1},\qquad 1\le i\le m-1.$$

For a trial solution $r_i=\lambda^i$, the characteristic equation is

$$p\lambda^2-\lambda+q=(\lambda-1)(p\lambda-q)=0.$$

If $p\ne q$, let $\rho=q/p$. The general solution is $r_i=A+B\rho^i$. Apply the two boundaries: $A+B=1$ and $A+B\rho^m=0$. Thus

$$\boxed{r_i=\frac{\rho^i-\rho^m}{1-\rho^m}}.$$

For $p=q=1/2$, the characteristic root is repeated. Use $r_i=A+Bi$, giving

$$\boxed{r_i=1-i/m}.$$

**Checks:** substitute $i=0,m$; verify that more starting capital lowers ruin probability; keep $i$ fixed when taking a large-casino limit.

## 5. Derive the expected duration

The first move uses one unit of time, so

$$d_i=1+pd_{i+1}+qd_{i-1}.$$

For $p\ne q$, a particular solution is $i/(q-p)$ because applying $p f_{i+1}-f_i+qf_{i-1}$ to it gives $-1$. Add the homogeneous solution and apply $d_0=d_m=0$:

$$\boxed{d_i=\frac{1}{q-p}\left[i-m\frac{1-\rho^i}{1-\rho^m}\right]}.$$

For $p=q=1/2$, the recurrence becomes

$$d_{i+1}-2d_i+d_{i-1}=-2.$$

The second difference of $-i^2$ is $-2$, so $d_i=-i^2+A+Bi$. The boundaries give $A=0$, $B=m$:

$$\boxed{d_i=i(m-i)}.$$

For $i=4,m=10$ in a fair game: ruin probability is $0.6$ and expected duration is $24$ rounds. Probability and duration answer different questions.

## 6. Recurrence is not the same as a finite mean return time

For an unrestricted walk on the integers, define the first return time $\tau_0^+=\inf\{n\ge1:X_n=0\}$ when starting at 0. A state is recurrent when the probability of returning is one, and transient otherwise.

For a symmetric one-dimensional walk,

$$\Pr_0(X_{2n}=0)=\binom{2n}{n}2^{-2n}\sim\frac1{\sqrt{\pi n}}.$$

The sum of return probabilities diverges, giving recurrence by the return-probability criterion. For a biased walk, the corresponding expression is $\binom{2n}{n}(pq)^n\sim(4pq)^n/\sqrt{\pi n}$; since $4pq<1$, it is summable and the walk is transient.

In the half-line ruin problem, keep initial capital $i>0$ fixed and let $m$ grow. When $p<q$, ruin is certain and its mean time is $i/(q-p)$. When $p=q$, ruin is still certain but its mean time is infinite. This also explains why the unrestricted symmetric walk is **null recurrent**: it returns almost surely but has infinite mean return time.

When $p>q$, half-line ruin has probability $(q/p)^i<1$. If the hitting time is set to infinity on paths that never ruin, its unconditional expectation is infinite. That is distinct from conditioning on eventual ruin.

## 7. A reusable first-step method

1. Specify the state and the event that ends the problem.
2. Define an unknown probability or expected remaining time for each state.
3. Write the boundary values first.
4. Condition on one transition. Add 1 only for elapsed-time questions.
5. Solve the resulting recurrence or linear system.
6. Check boundaries, units, symmetry, and a small numerical example.

For $k$ consecutive successes with success probability $s\in(0,1]$, let $E_j$ be the remaining wait after a current run of length $j$. Then

$$E_k=0,\qquad E_j=1+sE_{j+1}+(1-s)E_0\quad(0\le j<k).$$

Repeated substitution gives $E_0=\sum_{\ell=1}^k s^{-\ell}$. With $s=1/6,k=3$, this is $6+36+216=258$ rolls, agreeing with the original worked exercise. Using $1/s^k$ alone ignores the way runs overlap and reset.

## 8. Additional exercises

### A. Boundary and parity checks

For a walk starting at 0, calculate $\Pr(X_6=3)$ and $\Pr(X_6=2)$.

<details>
<summary>Solution</summary>

The first probability is zero by parity. The second requires four up-steps and two down-steps, so it is $15p^4q^2$.

</details>

### B. Initial probability warm-up

In the original slides, $\Pr(X=2)=1/4$, $\Pr(X=1)=3/4$, and $Y=3-X^2$. Find the mean and variance of $Y$, and determine independence.

<details>
<summary>Solution</summary>

$Y=2$ with probability $3/4$ and $Y=-1$ with probability $1/4$. Thus $\mathbb E[Y]=5/4$, $\mathbb E[Y^2]=13/4$, and $\operatorname{Var}(Y)=27/16$. They are dependent: $\Pr(Y=-1\mid X=2)=1\ne1/4$.

</details>

### C. Capital and duration

In a fair game with $m=20$, compare starting from $i=5$ and $i=10$. Does lower ruin probability always mean a shorter game?

<details>
<summary>Solution</summary>

Ruin probabilities are $3/4$ and $1/2$; expected durations are 75 and 100. The middle position maximizes $i(m-i)$, so lower ruin probability need not mean shorter duration.

</details>

### D. Monte Carlo and unfinished paths

Run [the Python experiment](random_walk_lab.py). Change the seed, number of paths, and stopping cap. Explain why reporting ruin among only completed paths can distort the result.

<details>
<summary>Solution</summary>

With a finite cap, unfinished paths are censored. Their eventual outcomes are unknown. The fraction already ruined is a lower bound on eventual ruin within the simulated cohort; adding all unfinished paths gives an upper bound. A mean capped duration estimates $\mathbb E[\min(T,c)]$, not $\mathbb E[T]$. Increase the cap or report censoring explicitly.

</details>

## Reading and links to the original materials

- [Original lecture slides](Cours_Applied_Probability_and_quantitative_reasoning_Session_2.pdf)
- [Original random-walk problem set and solutions](Problem_set_1_1.pdf)
- [Three consecutive sixes: worked solution](Markov%20Chain%20Exercise.pdf)
- Matthew Aldridge, MATH2750: [Random walk](https://mpaldridge.github.io/math2750/S02-random-walk.html) and [Gambler's ruin](https://mpaldridge.github.io/math2750/S03-gamblers-ruin.html), also cited in the original slides.

The Gaussian price exercise in the original problem set is an additive model with known parameters. Its intervals are prediction intervals, not confidence intervals for the mean. The model permits negative prices and is intended as a probability exercise.
