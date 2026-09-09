# Random Walks, Markov Chains & Gambler's Ruin

**Applied Probability & Quantitative Reasoning**  
**Charaf Zguiouar · Sorbonne School of Economics · Graduate level**  
Original lecture delivered on **13 January 2026**.

How can conditioning on a single step solve a probability problem about an entire random trajectory? This lecture connects random walks, absorbing Markov chains, and linear recurrence equations through gambler's ruin.

## Start here

| Material | Contents |
| --- | --- |
| [Lecture slides](Cours_Applied_Probability_and_quantitative_reasoning_Session_2.pdf) | Original 34-slide lecture: probability foundations, random walks, ruin probabilities, and expected duration. |
| [Expanded lecture notes](LECTURE_NOTES.md) | Step-by-step derivations, precise assumptions, recurrence versus mean return time, and additional exercises with solutions. |
| [Random-walk problem set](Problem_set_1_1.pdf) | Conditional probabilities and Gaussian random-walk prediction intervals, with worked solutions. |
| [Markov-chain exercise](Markov%20Chain%20Exercise.pdf) | Expected waiting time for three consecutive sixes, solved by first-step analysis. |
| [Python lab](random_walk_lab.py) | Exact finite-state calculations, seeded Monte Carlo, and explicit handling of unfinished paths. |

## Learning objectives

By the end, students should be able to:

- Choose a useful state and explain the Markov property.
- Derive the mean, variance, and reachable states of a simple random walk.
- Translate hitting probabilities and expected times into boundary-value recurrences.
- Solve gambler's ruin for fair and biased walks.
- Distinguish almost-sure return from finite expected return time.
- Check analytical results using simulation and interpret sampling error and censoring.

**Prerequisites:** conditional probability, expectation, variance, independence, and elementary algebra. The companion notes introduce the required recurrence-solving method.

## Suggested three-hour session

| Time | Activity |
| --- | --- |
| 0–25 min | Probability warm-up and choosing the Markov state. |
| 25–55 min | Random walks: increments, moments, parity, and conditional prediction. |
| 55–65 min | Break. |
| 65–110 min | Gambler's ruin: first-step equations and solution derivations. |
| 110–135 min | Expected duration, large-casino limits, and recurrence. |
| 135–165 min | Worked exercises and Python experiment. |
| 165–180 min | Student explanations, checks, and questions. |

## Run the Python lab

Requires **Python 3.9+**, with no third-party packages or external datasets:

```bash
git clone https://github.com/zgcharaf/Random-Walks-Recurrence-Gambler-s-Ruin-Lecture-Exercies.git
cd Random-Walks-Recurrence-Gambler-s-Ruin-Lecture-Exercies
python random_walk_lab.py
```

The script checks boundary conditions and recurrence identities, then compares exact values with 10,000 simulated paths for each of three win probabilities. Change the parameters in the final block to explore other scenarios.

## Why these problems matter

The same first-step reasoning appears in quantitative interviews, reliability models, queueing, and dynamic programming. Here, the emphasis is on stating assumptions, deriving a result, and checking it computationally.

The original PDFs remain available as delivered. The editable notes and Python lab provide a companion for revision and future teaching.

[Charaf's profile](https://github.com/zgcharaf) · [LinkedIn](https://www.linkedin.com/in/charaf-zguiouar/)
