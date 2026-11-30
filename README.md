<div align="center">
        <img src="./images/readme_cover.png" width="100%" style="display:block;">
</div>

# Mapping Structural Changes in Temporal Complex Networks via Matrix Profile: A European Energy Generation Case Study


> Detecting structural changes in interconnected energy systems is crucial for understanding how external shocks reshape energy generation patterns. We propose the **Structural Change Alert Signal (SCAS)**, a network-based framework for identifying periods of structural change in the European energy generation system. Using monthly data from ten countries and five energy categories (2016--2024), we construct rolling-window correlation networks after a log-differencing and standardization pipeline. A comprehensive set of eight topological metrics—including density, clustering, modularity, and assortativity—is extracted for each window. The **Matrix Profile** algorithm is then applied to detect anomalous temporal patterns (discords), which are aggregated into a binary SCAS with temporal persistence. Across 102 monthly windows, the framework flags 43 anomalies and successfully matches **24 of the 29 curated real-world events (83.7% precision)** within a two-month tolerance window. When compared against 1000 random baselines, the framework achieves a statistically significant **z-score of 2.32 (p < 0.05)**. The results demonstrate that structural densification and increased synchronization in the correlation network are strong indicators of systemic disruptions, such as the COVID-19 pandemic and the Russia-Ukraine energy crisis.

## Research Question
Can a network-based anomaly detection framework capture structural changes in European energy generation networks and temporally align them with documented external events?

Rather than assuming stationary relationships, this project builds a **time-varying correlation network** and applies **Matrix Profile** to identify anomalous windows. The research investigates three main questions:

1. Can structural changes in the correlation network be detected using global network metrics?
2. Do detected anomalies temporally align with documented geopolitical, market, climate, infrastructure, policy, and sanitary events?
3. How does the event match rate compare against a random baseline (1000 iterations)?

## Experimental Setup
The experiment investigates structural anomalies in European energy generation networks using sliding-window correlation graphs and anomaly detection.

### Overview of the Framework
The experimental framework consists of the following stages:
- Data collection and preprocessing (Real-E benchmark)
- Time series preprocessing (log-differencing and z-score)
- Temporal correlation network construction (rolling window)
- Network metric computation (8 topological metrics)
- Anomaly detection via Matrix Profile
- Structural Change Alert Signal Generation
- Validation against documented events


### Data Collection and Preprocessing
This study uses the **Real-E benchmark**, constructed from the ENTSO-E Transparency Platform and covering 39 European countries. We adopt the O20 version, which filters variables with an overlapping rate below 20%, yielding a subset with improved temporal coverage.

We use the "Actual Generation per Production Type" subset at the national level (CTY), consolidating the original production types into five broader categories: **Fossil, Nuclear, Hydro, Wind, and Solar**.

From this pool, we select ten major, highly interconnected countries: **Austria, Belgium, Czech Republic, France, Germany, Italy, Netherlands, Poland, Spain, and Switzerland**. The original 15-minute generation data are aggregated into monthly totals, yielding 50 time series (10 countries × 5 categories).

<div align="center">
  <img src="./images/agreggated_series.png" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 1. Data Collection and Preprocessing Pipeline.</strong></p>
</div>

<div align="center">
  <table style="border: 1px solid black;">
    <tr>
      <td style="padding: 0;">
        <img src="./images/image_cover.jpeg" width="100%" style="display:block;">
      </td>
    </tr>
  </table>
</div>

### Time Series Preprocessing
To reduce trend and scale effects, we apply two sequential transformations to each of the 50 time series:

**1. Logarithmic differencing**

```
Y_t = log(1 + X_t)

ΔY_t = Y_t − Y_{t−1} = log(1 + X_t) − log(1 + X_{t−1})
```

**2. Z-score normalization**

```
Z_t = (ΔY_t − μ_ΔY) / σ_ΔY
```

where μ_ΔY and σ_ΔY denote the mean and standard deviation of the differenced series. This step places all 50 time series on a common scale.

<div align="center">
  <img src="./images/preprocessing_final.png" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 1. Data Collection and Preprocessing Pipeline.</strong></p>
</div>



### Temporal Correlation Network Construction

<div align="center">
  <img src="./images/image_3.jpeg" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 3. Temporal Correlation Network Construction.</strong></p>
</div>

We employ a rolling-window approach with a window length of **L = 12 months** and a step size of one month. Given the 113 monthly observations from February 2015 to June 2024, this produces:

```
W = T − L + 1 = 113 − 12 + 1 = 102
```

For each window, pairwise Pearson correlations are computed among the available time series. The resulting correlations form a symmetric matrix:

```
R^(w) = [r_ij^(w)] ∈ [−1, 1]^(50×50)
```

We consider the upper triangular elements, yielding 1,225 unique pairwise correlations per window. Each matrix is transformed into a weighted signed graph:

```
G^(w) = (V, E^(w), W^(w))
```

An edge (i, j) is included when |r_ij^(w)| ≥ τ, with threshold τ = 0.5. The weight is the original correlation: w_ij^(w) = r_ij^(w).


An edge (i, j) is included when |r_ij^(w)| > τ, with threshold τ = 0.6. The weight is the original correlation: w_ij^(w) = r_ij^(w).

### Network Metrics
For each temporal network, we compute eight complementary network metrics, as summarized in Table 1.

<div align="center">
  <p><strong>Table 1. Network metrics extracted for each temporal window.</strong></p>

  <table>
    <tr>
      <th>Metric</th>
      <th>What it measures</th>
      <th>Reference</th>
    </tr>
    <tr><td>Density</td><td>Overall connectivity of the network</td><td>Wasserman & Faust (1994)</td></tr>
    <tr><td>Average Degree</td><td>Mean number of connections per node</td><td>—</td></tr>
    <tr><td>Maximum Degree</td><td>Degree of the most connected node (hub presence)</td><td>—</td></tr>
    <tr><td>Clustering</td><td>Local cohesion among neighboring nodes</td><td>Watts & Strogatz (1998)</td></tr>
    <tr><td>Transitivity</td><td>Global clustering coefficient</td><td>—</td></tr>
    <tr><td>Modularity</td><td>Strength of division into communities</td><td>Newman (2004)</td></tr>
    <tr><td>Assortativity</td><td>Tendency of hubs to connect to other hubs</td><td>Newman (2002)</td></tr>
    <tr><td>Components</td><td>Number of connected components (fragmentation)</td><td>—</td></tr>
  </table>
</div>

### Anomaly Detection via Matrix Profile
We apply the **Matrix Profile** algorithm to each of the eight metric time series. Subsequences with large distances (discords) represent patterns maximally different from all others. For each metric, we use a subsequence length of **m = 12 months** and retain the **top-k = 3 discords** as candidate anomalies. To prevent overlapping anomalies describing the same event, we enforce an exclusion zone of 6 months. The timestamp of each detected discord is recorded at the endpoint of its subsequence.

### Structural Change Alert Signal (SCAS)
Whenever an anomaly is detected in any of the metrics, the SCAS is activated (S_t = 1). The signal remains active for the subsequent **two months** (decay window), after which it returns to S_t = 0, unless another anomaly is detected.

<div align="center">
  <img src="./images/scas_diagram.png" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 4. SCAS diagram.</strong></p>
</div>

### Validation against Documented Events
An anomaly is considered a match if it falls within a **two-month tolerance** (± 2 months) of a documented event. We curated a list of 29 events spanning six categories: Geopolitical, Market, Climate, Infrastructure, Policy, and Sanitary.

<div align="center">
  <p><strong>Table 2. Documented events used for validation, grouped by category.</strong></p>

  <table>
    <tr>
      <th>Date</th>
      <th>Event</th>
      <th>Category</th>
    </tr>
    <tr><td>2016-06</td><td>Brexit</td><td>Geopolitical</td></tr>
    <tr><td>2018-07</td><td>Drought and heatwave</td><td>Climate</td></tr>
    <tr><td>2018-09</td><td>CO₂ price crisis</td><td>Market</td></tr>
    <tr><td>2019-01</td><td>German nuclear phase-out (1)</td><td>Infrastructure</td></tr>
    <tr><td>2019-06</td><td>Record heatwave</td><td>Climate</td></tr>
    <tr><td>2019-06</td><td>Clean Energy Package</td><td>Policy</td></tr>
    <tr><td>2020-01</td><td>Brexit formalized</td><td>Geopolitical</td></tr>
    <tr><td>2020-03</td><td>COVID-19</td><td>Sanitary</td></tr>
    <tr><td>2020-04</td><td>Negative oil prices</td><td>Market</td></tr>
    <tr><td>2020-09</td><td>55% renewable target</td><td>Policy</td></tr>
    <tr><td>2021-01</td><td>Biden rejoins Paris Agreement</td><td>Geopolitical</td></tr>
    <tr><td>2021-01</td><td>German nuclear phase-out (2)</td><td>Infrastructure</td></tr>
    <tr><td>2021-07</td><td>Germany/Belgium floods</td><td>Climate</td></tr>
    <tr><td>2021-09</td><td>Gas crisis</td><td>Market</td></tr>
    <tr><td>2021-10</td><td>Global energy crisis</td><td>Market</td></tr>
    <tr><td>2022-02</td><td>Ukraine invasion</td><td>Geopolitical</td></tr>
    <tr><td>2022-04</td><td>French nuclear issues</td><td>Infrastructure</td></tr>
    <tr><td>2022-05</td><td>REPowerEU</td><td>Policy</td></tr>
    <tr><td>2022-06</td><td>Extreme drought</td><td>Climate</td></tr>
    <tr><td>2022-08</td><td>Gas at €300/MWh</td><td>Market</td></tr>
    <tr><td>2022-09</td><td>Nord Stream sabotage</td><td>Geopolitical</td></tr>
    <tr><td>2022-12</td><td>Gas price cap</td><td>Market</td></tr>
    <tr><td>2023-04</td><td>German nuclear phase-out (3)</td><td>Infrastructure</td></tr>
    <tr><td>2023-06</td><td>French nuclear recovery</td><td>Infrastructure</td></tr>
    <tr><td>2023-07</td><td>Hottest July on record</td><td>Climate</td></tr>
    <tr><td>2023-10</td><td>Israel-Hamas war</td><td>Geopolitical</td></tr>
    <tr><td>2023-10</td><td>Electricity market reform</td><td>Policy</td></tr>
    <tr><td>2024-01</td><td>Mild winter</td><td>Climate</td></tr>
  </table>
</div>

## Results

### Time Series Preprocessing
The top panel shows the raw time series (in TWh), highlighting heterogeneous scales and outliers. The bottom panel presents the standardized time series via z-score normalization.

<div align="center">
  <img src="./images/raw_vs_standardized.png" width="100%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 5. Time Series Preprocessing.</strong></p>
</div>

### Evolution of Network
The progressive densification and shifting connectivity patterns across snapshots reveal structural changes in the interdependence of energy generation profiles over time. Red edges indicate positive correlations (co-movement), while blue edges indicate negative correlations.

<div align="center">
  <img src="./images/evolution_of_network.png" width="100%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 6. Evolution of Network.</strong></p>
</div>

### Temporal Network Metrics
The temporal evolution of the eight topological metrics reveals a pronounced regime shift around 2020. Density, average degree, and clustering rise sharply, while modularity and the number of connected components decline, indicating a transition to a highly synchronized network. The co-occurrence of anomalies across multiple metrics suggests periods of structural reconfiguration.

<div align="center">
  <img src="./images/network_metrics_time_series.png" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 7. Temporal Network Metrics.</strong></p>
</div>

### Event-Discord Match & Statistical Validation
Table 3 summarizes the alignment between the 29 documented events and the detected anomalies. The framework flagged 43 anomalies and successfully matched 24 of the 29 events (83.7% precision).

<div align="center">
  <p><strong>Table 3. Alignment between documented events and detected discords.</strong></p>

  <table>
    <tr>
      <th>Event Date</th>
      <th>Event</th>
      <th>Category</th>
      <th>Matched</th>
    </tr>
    <tr><td>2016-06</td><td>Brexit</td><td>Geopolitics</td><td>False</td></tr>
    <tr><td>2018-07</td><td>Drought and Heatwave</td><td>Climate</td><td>True</td></tr>
    <tr><td>2018-09</td><td>CO2 Crisis</td><td>Market</td><td>True</td></tr>
    <tr><td>2019-01</td><td>German Nuclear Phase-out (1)</td><td>Infrastructure</td><td>True</td></tr>
    <tr><td>2019-06</td><td>Record Heatwave</td><td>Climate</td><td>True</td></tr>
    <tr><td>2019-06</td><td>Clean Energy Package</td><td>Policy</td><td>True</td></tr>
    <tr><td>2020-01</td><td>Brexit Formalized</td><td>Geopolitics</td><td>True</td></tr>
    <tr><td>2020-03</td><td>COVID-19</td><td>Health</td><td>True</td></tr>
    <tr><td>2020-04</td><td>Negative Oil Prices</td><td>Market</td><td>True</td></tr>
    <tr><td>2020-09</td><td>55% Renewable Energy Target</td><td>Policy</td><td>True</td></tr>
    <tr><td>2021-01</td><td>Biden Rejoins the Paris Agreement</td><td>Geopolitics</td><td>True</td></tr>
    <tr><td>2021-01</td><td>German Nuclear Phase-out (2)</td><td>Infrastructure</td><td>True</td></tr>
    <tr><td>2021-07</td><td>Germany/Belgium Floods</td><td>Climate</td><td>True</td></tr>
    <tr><td>2021-09</td><td>Gas Crisis</td><td>Market</td><td>False</td></tr>
    <tr><td>2021-10</td><td>Global Energy Crisis</td><td>Market</td><td>True</td></tr>
    <tr><td>2022-02</td><td>Invasion of Ukraine</td><td>Geopolitics</td><td>True</td></tr>
    <tr><td>2022-04</td><td>French Nuclear Power Issues</td><td>Infrastructure</td><td>True</td></tr>
    <tr><td>2022-05</td><td>REPowerEU</td><td>Policy</td><td>True</td></tr>
    <tr><td>2022-06</td><td>Extreme Drought</td><td>Climate</td><td>True</td></tr>
    <tr><td>2022-08</td><td>Gas Prices Reach €300/MWh</td><td>Market</td><td>True</td></tr>
    <tr><td>2022-09</td><td>Nord Stream Sabotage</td><td>Geopolitics</td><td>True</td></tr>
    <tr><td>2022-12</td><td>Gas Price Cap</td><td>Market</td><td>False</td></tr>
    <tr><td>2023-04</td><td>German Nuclear Phase-out (3)</td><td>Infrastructure</td><td>False</td></tr>
    <tr><td>2023-06</td><td>French Nuclear Recovery</td><td>Infrastructure</td><td>True</td></tr>
    <tr><td>2023-07</td><td>Hottest July on Record</td><td>Climate</td><td>True</td></tr>
    <tr><td>2023-10</td><td>Israel-Hamas War</td><td>Geopolitics</td><td>True</td></tr>
    <tr><td>2023-10</td><td>Electricity Market Reform</td><td>Policy</td><td>True</td></tr>
    <tr><td>2024-01</td><td>Mild Winter</td><td>Climate</td><td>True</td></tr>
  </table>
</div>

#### Random Baseline Comparison
To evaluate whether the observed match rate could be attributed to chance, we generated **1000 random baselines** by sampling the same number of timestamps as the detected anomalies from the entire timeline. The random baseline yielded a mean precision of 71.4% with a standard deviation of 5.3%. This results in a **z-score of 2.32**, which is statistically significant at the 95% confidence level (z > 1.96).

<div align="center">
  <p><strong>Table 4. Match rate against random baseline (tolerance window of ±2 months).</strong></p>

  <table>
    <tr>
      <th>Method</th>
      <th>Match Rate</th>
    </tr>
    <tr><td>Event-based matching (SCAS)</td><td>83.7% (24/29)</td></tr>
    <tr><td>Random baseline (1000 iterations)</td><td>71.4% ± 5.3%</td></tr>
    <tr><td>Gain</td><td>+12.3 pp</td></tr>
    <tr><td>z-score</td><td>2.32</td></tr>
  </table>
</div>

## Discussion
The results demonstrate that the proposed framework successfully identifies structural anomalies in the European energy generation network, achieving a statistically significant match rate against documented real-world events (z = 2.32, p < 0.05). More importantly, the temporal evolution of the topological metrics reveals a clear physical narrative: the European grid shifted from a decentralized, nationally oriented structure (2016–2019) to a highly synchronized, densely connected network (2020–2024). 

This structural densification reflects the shared shocks experienced by the continent, such as the COVID-19 demand drop and the Russia-Ukraine energy crisis. Unlike traditional point-based anomaly detectors that flag extreme generation volumes (e.g., a sudden drop in French nuclear output), the Matrix Profile identifies discordant structural patterns. This allows the framework to capture the systemic reconfiguration of the grid rather than just a single country's generation spike.

### Findings
- A network-based framework (SCAS) was proposed to detect structural changes in European energy generation networks.
- The rolling-window correlation network combined with Matrix Profile successfully identified anomalous temporal patterns.
- The SCAS matched **24 of 29 documented events (83.7%)** within a two-month tolerance window.
- Density, clustering, and modularity were the most relevant metrics for detecting changes.
- The random baseline comparison (71.4% ± 5.3%) shows a statistically significant **z-score of 2.32**, confirming that the results are meaningful and not random fluctuations.
- The co-occurrence of anomalies across multiple metrics around 2020 and 2022 suggests periods of systemic stress and structural reconfiguration.

### Limitations and Future Work
- **Limitations:** The monthly temporal resolution may smooth out short-term, high-impact events, and the fixed hyperparameters (window size and correlation threshold) might not be universally optimal.
- **Future Work:**
  - Implementing formal hyperparameter optimization and a strict train-test split to ensure generalization.
  - Applying unsupervised clustering of network states to define "pre-crisis" and "post-crisis" topological regimes.
  - Modeling the **contagion effect** across the network using techniques such as epidemic spreading models (SIR) or dynamic Bayesian networks.
  - Adapting the framework to daily/weekly resolution and integrating Graph Neural Networks (GNNs) for predictive modeling.

## References
1. Trebbien, J., et al. (2024). *Patterns of European energy generation and consumption*. Nature Communications.
2. Rydin, Y., et al. (2022). *Complexity and resilience of European energy systems*. Energy Policy.
3. Baek, Y., et al. (2025). *Detecting non-stationarity in energy time series*. Applied Energy.
4. Han, J., et al. (2022). *Complex network analysis of energy systems: A review*. Renewable and Sustainable Energy Reviews.
5. Yeh, C. C. M., et al. (2016). *Matrix Profile I: All Pairs Similarity Joins for Time Series*. IEEE ICDM.
6. Shao, Z., et al. (2025). *Real-E: A benchmark dataset for European energy systems*. Scientific Data.
7. Wasserman, S., & Faust, K. (1994). *Social Network Analysis: Methods and Applications*. Cambridge University Press.
8. Watts, D. J., & Strogatz, S. H. (1998). *Collective dynamics of 'small-world' networks*. Nature.
9. Newman, M. E. J. (2004). *Fast algorithm for detecting community structure in networks*. Physical Review E.
10. Newman, M. E. J. (2002). *Assortative mixing in networks*. Physical Review Letters.
