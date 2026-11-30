<div align="center">
        <img src="./images/readme_cover.png" width="100%" style="display:block;">
</div>

# Mapping Structural Changes in Temporal Complex Networks via Matrix Profile: A European Energy Generation Case Study

> Detecting structural changes in interconnected energy systems is crucial for understanding how external shocks reshape energy generation patterns. We propose a network-based framework for identifying periods of structural change in the European energy generation system. Using monthly data from ten countries and five energy categories (2016–2024), we construct rolling-window correlation networks after a log-differencing and standardization pipeline. A comprehensive set of eight topological metrics—including density, clustering, modularity, and assortativity—is extracted for each window. The **Matrix Profile** algorithm is then applied to detect anomalous temporal patterns (discords), which are aggregated into a binary alert signal with temporal persistence. Across 102 monthly windows, the framework flags 43 anomalies and successfully matches **24 of the 29 curated real-world events (83.7% precision)** within a two-month tolerance window. When compared against 1000 random baselines, the framework achieves a statistically significant **z-score of 2.32 (p < 0.05)**. The results demonstrate that structural densification and increased synchronization in the correlation network are strong indicators of systemic disruptions, such as the COVID-19 pandemic and the Russia-Ukraine energy crisis.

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
- Binary alert signal generation
- Validation against documented events

### Methodology Pipeline

<div align="center">
  <img src="./images/methodology_pipeline_1.png" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 1. Overview of the proposed structural anomaly detection pipeline.</strong></p>
</div>

### Dataset
This study uses the **Real-E benchmark**, constructed from the ENTSO-E Transparency Platform and covering 39 European countries. We adopt the O20 version, which filters variables with an overlapping rate below 20%, yielding a subset with improved temporal coverage.

We use the "Actual Generation per Production Type" subset at the national level (CTY), consolidating the original production types into five broader categories: **Fossil, Nuclear, Hydro, Wind, and Solar**.

From this pool, we select ten major, highly interconnected countries: **Austria, Belgium, Czech Republic, France, Germany, Italy, Netherlands, Poland, Spain, and Switzerland**. The original 15-minute generation data are aggregated into monthly totals, yielding 50 time series (10 countries × 5 categories).

<div align="center">
  <img src="./images/agreggated_series.png" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 2. Aggregated monthly generation profiles across the ten selected European countries.</strong></p>
</div>

### Time Series Preprocessing
To reduce trend and scale effects, we apply two sequential transformations to each of the 50 time series. First, we apply a logarithmic transformation followed by first-order differencing to compute the month-to-month variation of each series. This step removes long-term trends and stabilizes the variance while preserving the temporal dynamics of the generation profiles. Second, we standardize each differenced series using z-score normalization, subtracting its mean and dividing by its standard deviation. This final step places all 50 time series on a common scale, ensuring that no single country or energy category dominates the correlation structure due to its absolute magnitude.

<div align="center">
  <img src="./images/preprocessing_final.png" width="80%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 3. Comparison between raw generation series and preprocessed series after log-differencing and z-score normalization.</strong></p>
</div>

### Network Evolution and Detected Structural Changes
The progressive densification and shifting connectivity patterns across snapshots reveal structural changes in the interdependence of energy generation profiles over time. Red edges indicate positive correlations (co-movement), while blue edges indicate negative correlations. Notably, the network structure reorganizes substantially around 2020 and 2022, visually motivating the need for a structural anomaly detection framework.

<div align="center">
  <img src="./images/network_aggregated_evolution.png" width="100%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 4. Temporal evolution of the signed correlation network (2016–2024).</strong></p>
</div>

The temporal evolution of the eight topological metrics reveals a pronounced regime shift around 2020. Density, average degree, and clustering rise sharply, while modularity and the number of connected components decline, indicating a transition to a highly synchronized network.

<div align="center">
  <img src="./images/network_metrics_over_time.png" width="100%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 5. Temporal evolution of the topological network metrics.</strong></p>
</div>

To validate whether these structural changes align with real-world disruptions, we aggregate the anomalies detected by the Matrix Profile into a binary alert signal and cross-reference them with 29 documented events. The alignment between active alert periods and events is substantial, with the framework successfully identifying major systemic disruptions such as the COVID-19 pandemic and the Russia-Ukraine energy crisis, show in the table bellow


<table style="width:80%; font-size:10px; border-collapse:collapse; line-height:1.2;">
  <thead>
    <tr>
      <th style="padding:3px 5px;">Event Date</th>
      <th style="padding:3px 5px;">Event</th>
      <th style="padding:3px 5px;">Category</th>
      <th style="padding:3px 5px;">Matched</th>
      <th style="padding:3px 5px;">Anomaly Metrics</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="padding:3px 5px;">2015-07-01</td><td style="padding:3px 5px;">Greek Crisis</td><td style="padding:3px 5px;">geopolitics</td><td style="padding:3px 5px;">False</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2016-06-01</td><td style="padding:3px 5px;">Brexit</td><td style="padding:3px 5px;">geopolitics</td><td style="padding:3px 5px;">False</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2018-07-01</td><td style="padding:3px 5px;">Drought and Heatwave</td><td style="padding:3px 5px;">climate</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">modularity, assortativity, clustering, n_components, max_degree</td></tr>
    <tr><td style="padding:3px 5px;">2018-09-01</td><td style="padding:3px 5px;">CO2 Crisis</td><td style="padding:3px 5px;">market</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">clustering, n_components, max_degree</td></tr>
    <tr><td style="padding:3px 5px;">2019-01-01</td><td style="padding:3px 5px;">German Nuclear Phase-out (1)</td><td style="padding:3px 5px;">infrastructure</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">n_components</td></tr>
    <tr><td style="padding:3px 5px;">2019-06-01</td><td style="padding:3px 5px;">Record Heatwave</td><td style="padding:3px 5px;">climate</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">max_degree, modularity</td></tr>
    <tr><td style="padding:3px 5px;">2019-06-01</td><td style="padding:3px 5px;">Clean Energy Package</td><td style="padding:3px 5px;">policy</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">max_degree, modularity</td></tr>
    <tr><td style="padding:3px 5px;">2020-01-01</td><td style="padding:3px 5px;">Brexit Formalized</td><td style="padding:3px 5px;">geopolitics</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">n_components, assortativity, transitivity</td></tr>
    <tr><td style="padding:3px 5px;">2020-03-01</td><td style="padding:3px 5px;">COVID-19</td><td style="padding:3px 5px;">health</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">assortativity, transitivity</td></tr>
    <tr><td style="padding:3px 5px;">2020-04-01</td><td style="padding:3px 5px;">Negative Oil Prices</td><td style="padding:3px 5px;">market</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, max_degree</td></tr>
    <tr><td style="padding:3px 5px;">2020-09-01</td><td style="padding:3px 5px;">55% Renewable Energy Target</td><td style="padding:3px 5px;">policy</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">assortativity, density, avg_degree</td></tr>
    <tr><td style="padding:3px 5px;">2021-01-01</td><td style="padding:3px 5px;">Biden Rejoins the Paris Agreement</td><td style="padding:3px 5px;">geopolitics</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2021-01-01</td><td style="padding:3px 5px;">German Nuclear Phase-out (2)</td><td style="padding:3px 5px;">infrastructure</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2021-07-01</td><td style="padding:3px 5px;">Germany/Belgium Floods</td><td style="padding:3px 5px;">climate</td><td style="padding:3px 5px;">False</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2021-09-01</td><td style="padding:3px 5px;">Gas Crisis</td><td style="padding:3px 5px;">market</td><td style="padding:3px 5px;">False</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2021-10-01</td><td style="padding:3px 5px;">Global Energy Crisis</td><td style="padding:3px 5px;">market</td><td style="padding:3px 5px;">False</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2022-02-01</td><td style="padding:3px 5px;">Invasion of Ukraine</td><td style="padding:3px 5px;">geopolitics</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">modularity</td></tr>
    <tr><td style="padding:3px 5px;">2022-04-01</td><td style="padding:3px 5px;">French Nuclear Power Issues</td><td style="padding:3px 5px;">infrastructure</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">—</td></tr>
    <tr><td style="padding:3px 5px;">2022-05-01</td><td style="padding:3px 5px;">REPowerEU</td><td style="padding:3px 5px;">policy</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">max_degree</td></tr>
    <tr><td style="padding:3px 5px;">2022-06-01</td><td style="padding:3px 5px;">Extreme Drought</td><td style="padding:3px 5px;">climate</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">max_degree</td></tr>
    <tr><td style="padding:3px 5px;">2022-08-01</td><td style="padding:3px 5px;">Gas Prices Reach €300/MWh</td><td style="padding:3px 5px;">market</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">max_degree</td></tr>
    <tr><td style="padding:3px 5px;">2022-09-01</td><td style="padding:3px 5px;">Nord Stream Sabotage</td><td style="padding:3px 5px;">geopolitics</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">max_degree, transitivity, avg_degree, modularity, clustering, density, assortativity</td></tr>
    <tr><td style="padding:3px 5px;">2022-12-01</td><td style="padding:3px 5px;">Gas Price Cap</td><td style="padding:3px 5px;">market</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, avg_degree, modularity, clustering, density, assortativity, n_components</td></tr>
    <tr><td style="padding:3px 5px;">2023-04-01</td><td style="padding:3px 5px;">German Nuclear Phase-out (3)</td><td style="padding:3px 5px;">infrastructure</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, assortativity, avg_degree, density</td></tr>
    <tr><td style="padding:3px 5px;">2023-06-01</td><td style="padding:3px 5px;">French Nuclear Recovery</td><td style="padding:3px 5px;">infrastructure</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, assortativity, avg_degree, density</td></tr>
    <tr><td style="padding:3px 5px;">2023-07-01</td><td style="padding:3px 5px;">Hottest July on Record</td><td style="padding:3px 5px;">climate</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, assortativity, avg_degree, density</td></tr>
    <tr><td style="padding:3px 5px;">2023-10-01</td><td style="padding:3px 5px;">Israel-Hamas War</td><td style="padding:3px 5px;">geopolitics</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, clustering</td></tr>
    <tr><td style="padding:3px 5px;">2023-10-01</td><td style="padding:3px 5px;">Electricity Market Reform</td><td style="padding:3px 5px;">policy</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, clustering</td></tr>
    <tr><td style="padding:3px 5px;">2024-01-01</td><td style="padding:3px 5px;">Mild Winter</td><td style="padding:3px 5px;">climate</td><td style="padding:3px 5px;">True</td><td style="padding:3px 5px;">transitivity, clustering, modularity</td></tr>
  </tbody>
</table>

to Better Visualization we Transform this table in a Figure Bellow:

<div align="center">
  <img src="./images/result_mp_metrics.png" width="100%" style="margin-left: auto; margin-right: auto; display:block; border: 1px solid black;">
  <p align="center"><strong>Figure 6. Binary alert signal aligned with documented real-world events.</strong></p>
</div>

Quantitatively, the framework flagged 43 anomalies and matched 24 of the 29 events, achieving a precision of 83.7%. A random baseline comparison using 1000 iterations yielded a mean precision of 71.4% (± 5.3%), resulting in a statistically significant z-score of 2.32 (p < 0.05), as summarized below.

<div align="center">
  <p><strong>Table 1. Match rate against random baseline (±2 months tolerance).</strong></p>
  <table>
    <tr>
      <th><strong>Method</strong></th>
      <th><strong>Match Rate</strong></th>
    </tr>
    <tr>
      <td>Event-based matching</td>
      <td>83.7% (24/29)</td>
    </tr>
    <tr>
      <td>Random baseline (1000 iterations)</td>
      <td>71.4% ± 5.3%</td>
    </tr>
    <tr>
      <td>Gain</td>
      <td>+12.3 pp</td>
    </tr>
    <tr>
      <td><em>z</em>-score</td>
      <td>2.32</td>
    </tr>
  </table>
</div>

## Findings

- **Effective Structural Detection:** A network-based framework was proposed and successfully detected structural changes in European energy generation networks by applying Matrix Profile to rolling-window correlation topologies.
- **Significant Event Alignment:** The binary alert signal matched **24 of 29 documented events (83.7% precision)** within a ±2-month tolerance window, capturing major systemic shocks like the COVID-19 pandemic and the Russia-Ukraine energy crisis.
- **Statistical Significance:** When compared against 1000 random baselines, the framework achieved a **z-score of 2.32 (p < 0.05)**, confirming that the temporal alignment between detected anomalies and external events is statistically meaningful rather than a random fluctuation.
- **Key Metrics:** Density, clustering, and modularity were the most frequently triggered metrics, indicating that systemic stress manifests primarily as network densification and synchronization rather than isolated nodal changes.
- **Regime Shift Discovery:** The temporal evolution of the topological metrics revealed a pronounced regime shift around 2020, transitioning from a decentralized, nationally oriented grid to a highly synchronized, densely connected network.

## Limitations

- **Temporal Resolution:** The monthly aggregation inherently smooths out short-term, high-impact events (e.g., sudden infrastructure failures, storms, or daily market fluctuations), which may be invisible to the current framework.
- **Fixed Hyperparameters:** The window size (\(L=12\)) and correlation threshold (\(\tau=0.6\)) were chosen based on domain knowledge but might not be universally optimal across different energy markets or time periods.
- **Limited Statistical Power:** The validation is based on a curated dataset of 29 documented events. A larger and more diverse event catalog would provide stronger statistical evidence and reduce the likelihood of random matches.
- **Correlation vs. Causality:** The framework identifies structural co-movements (correlations) but does not infer the direction of causality. A shock in one country may trigger a structural shift in another, but the current method does not explicitly trace this propagation path.

## Future Work

- **Hyperparameter Optimization & Validation:** Implement formal optimization protocols (e.g., Bayesian optimization) and a strict train-test split to ensure the anomaly detector generalizes to unseen future disruptions.
- **Topological Clustering:** Leverage unsupervised clustering on the structural metrics to define "pre-crisis" and "post-crisis" topological regimes, allowing for the quantification of deviations from a historical baseline.
- **Contagion and Information Flow:** Extend the framework to model the *contagion effect* across the network. Techniques such as epidemic spreading models (SIR) or dynamic Bayesian networks could trace how a shock in one country/source propagates and identify systemically important nodes.
- **Daily/Weekly Resolution:** Adapt the rolling-window construction to higher temporal resolutions (daily or weekly) to capture short-term disruptions that are smoothed out by monthly aggregation.
- **Predictive Modeling:** Integrate Graph Neural Networks (GNNs) to shift the framework from retrospective anomaly detection to forecasting impending structural densification or fragmentation.

## How to Run

### 1. Prerequisites
Make sure you have `curl` and `git` installed on your system. The project uses **Pyenv** for Python version management and **Poetry** for dependency management.

### 2. Install Pyenv and Poetry
Run the following commands to install and configure the environment:

```bash
# Install Pyenv
curl -fsSL https://pyenv.run | bash
export PATH="$HOME/.pyenv/bin:$PATH"
eval "$(pyenv init -)"
eval "$(pyenv virtualenv-init -)"

# Install Python 3.11.8 and set it locally
pyenv install 3.11.8
pyenv local 3.11.8

# Install Poetry
curl -sSL https://install.python-poetry.org | python3 -
export PATH="$HOME/.local/bin:$PATH"

git clone https://github.com/quantyma/quantyma-research/tree/main/quantyma-article-005
cd quantyma-article-005

# Configure Poetry to create the virtual environment inside the project
poetry config virtualenvs.in-project true

# Install all dependencies
poetry install

#Execute the main script using Poetry:
poetry run python run.py

```

## Special Thanks

We would like to thank the Institute of Mathematical and Computer Sciences (ICMC-USP) for its academic environment and support. Special thanks to Professor Diego Furtado Silva for his lectures on Machine Learning for Time Series, which provided valuable insights and inspiration for this work."

