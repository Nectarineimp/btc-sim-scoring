# Forward 12-Month Bitcoin Pricing Models: Empirical Performance Audit

## 1. Executive Cumulative Leaderboard

| Rank | Model | Mean Composite Loss | Mean CRPS | Mean SMAD (%) | Total Coverage Penalty (ECP) | Status |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **#1** | `gatekeeper` | **10.82** | 5,544.4 | 9.51% | 175 | Active Anchor |
| **#2** | `regimeecho` | **12.00** | 6,845.0 | 11.19% | 175 | Active Anchor |
| **#3** | `echophase` | **17.65** | 10,621.0 | 20.44% | 200 | Under Review |
| **#4** | `truetether` | **34.46** | 17,056.4 | 31.64% | 550 | Under Review |
| **#5** | `tailwhip` | **35.64** | 18,277.0 | 33.42% | 550 | Under Review |
| **#6** | `chamberlain` | **35.73** | 18,035.5 | 31.97% | 575 | Under Review |

---

## 2. Monthly Performance Matrix

| Month | 1st Place | 2nd Place | 3rd Place | 4th Place | 5th Place | 6th Place | Realized Range |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **2026-05** | `truetether` | `tailwhip` | `regimeecho` | `echophase` | `gatekeeper` | `chamberlain` | $72,436 -$82,792 |
| **2026-06** | `gatekeeper` | `regimeecho` | `echophase` | `truetether` | `tailwhip` | `chamberlain` | $58,076 -$73,970 |
| **2026-07** | `gatekeeper` | `regimeecho` | `echophase` | `truetether` | `tailwhip` | `chamberlain` | $57,748 -$66,910 |
| **2026-08** | `gatekeeper` | `regimeecho` | `echophase` | `truetether` | `chamberlain` | `tailwhip` | $62,227 -$81,347 |
| **2026-09** | `regimeecho` | `gatekeeper` | `echophase` | `truetether` | `chamberlain` | `tailwhip` | $74,945 -$87,364 |
| **2026-10** | `regimeecho` | `gatekeeper` | `echophase` | `truetether` | `chamberlain` | `tailwhip` | $76,190 -$87,146 |
| **2026-11** | `gatekeeper` | `regimeecho` | `echophase` | `truetether` | `chamberlain` | `tailwhip` | $55,150 -$81,080 |

---

## 3. Model Diagnostic Inferences

### `gatekeeper` (Cumulative Rank #1)
- **Mean Composite Loss**: 10.8243
- **Continuous Ranked Probability Score (CRPS)**: 5,544.40
- **Scaled Median Absolute Deviation (SMAD)**: 9.51%
- **Total Empirical Coverage Penalty (ECP)**: 175 points
- **Diagnostic Assessment**: Achieved top-tier probabilistic calibration (lowest CRPS and 9.51% SMAD) by successfully gating volatility against institutional rebalancing windows, though early boundary penalties during May absorption kept coverage penalties at 175 points.

### `regimeecho` (Cumulative Rank #2)
- **Mean Composite Loss**: 11.9956
- **Continuous Ranked Probability Score (CRPS)**: 6,844.98
- **Scaled Median Absolute Deviation (SMAD)**: 11.19%
- **Total Empirical Coverage Penalty (ECP)**: 175 points
- **Diagnostic Assessment**: Demonstrates market-leading fidelity by maintaining strict stationarity around empirical Era 4 residual increments. Avoided parameter runaway entirely during the summer liquidity slump, producing competitive median error (11.19% SMAD) and minimal tail violations.

### `echophase` (Cumulative Rank #3)
- **Mean Composite Loss**: 17.6487
- **Continuous Ranked Probability Score (CRPS)**: 10,621.03
- **Scaled Median Absolute Deviation (SMAD)**: 20.44%
- **Total Empirical Coverage Penalty (ECP)**: 200 points
- **Diagnostic Assessment**: Successfully tracked the 285-day sub-annual rebalancing harmonic. While starting slightly elevated during the May-June drawdown, it converged directly into median actuals by September-October, demonstrating strong mid-cycle dynamic elasticity with a competitive 20.44% SMAD.

### `truetether` (Cumulative Rank #4)
- **Mean Composite Loss**: 34.4629
- **Continuous Ranked Probability Score (CRPS)**: 17,056.35
- **Scaled Median Absolute Deviation (SMAD)**: 31.64%
- **Total Empirical Coverage Penalty (ECP)**: 550 points
- **Diagnostic Assessment**: Continuous Ornstein-Uhlenbeck mean reversion provided structural bounds, but constant secular drift pressure created an upward bias (+$23,900 median offset), triggering recurrent core boundary breaches during prolonged horizontal absorption (Total ECP: 550).

### `tailwhip` (Cumulative Rank #5)
- **Mean Composite Loss**: 35.6354
- **Continuous Ranked Probability Score (CRPS)**: 18,277.04
- **Scaled Median Absolute Deviation (SMAD)**: 33.42%
- **Total Empirical Coverage Penalty (ECP)**: 550 points
- **Diagnostic Assessment**: Discontinuous Poisson jumps injected excessive tail dispersion into quiet summer trading blocks. The model over-estimated downside tail risk while lifting median paths, resulting in elevated CRPS loss and repeated core band penalties (550 ECP).

### `chamberlain` (Cumulative Rank #6)
- **Mean Composite Loss**: 35.7343
- **Continuous Ranked Probability Score (CRPS)**: 18,035.46
- **Scaled Median Absolute Deviation (SMAD)**: 31.97%
- **Total Empirical Coverage Penalty (ECP)**: 575 points
- **Diagnostic Assessment**: Coupled stochastic volatility architecture struggled with the low-volatility summer grind. Negative leverage correlation assumptions produced diffusive spread widening rather than tight compression, accumulating a high composite penalty index (35.73).
