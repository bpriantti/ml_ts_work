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


### Temporal Complex Network Construction Pipeline

<div align="center">
  <img src="./images/image_3.jpeg" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 3. Temporal Correlation Network Construction.</strong></p>
</div>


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


### Network Evolution and Detected Structural Changes
The progressive densification and shifting connectivity patterns across snapshots reveal structural changes in the interdependence of energy generation profiles over time. Red edges indicate positive correlations (co-movement), while blue edges indicate negative correlations. Notably, the network structure reorganizes substantially around 2020 and 2022, visually motivating the need for a structural anomaly detection framework.

<div align="center">
  <img src="./images/network_aggregated_evolution.png" width="100%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 4. Temporal Evolution of the Correlation Network.</strong></p>
</div>

The temporal evolution of the eight topological metrics reveals a pronounced regime shift around 2020. Density, average degree, and clustering rise sharply, while modularity and the number of connected components decline, indicating a transition to a highly synchronized network.



### Validation against Documented Events
An anomaly is considered a match if it falls within a **two-month tolerance** (± 2 months) of a documented event. We curated a list of 29 events spanning six categories: Geopolitical, Market, Climate, Infrastructure, Policy, and Sanitary.





