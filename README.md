# GNSS Satellite Signal Quality Monitoring

A Python-based GNSS satellite signal analysis project that evaluates satellite communication link readiness using satellite elevation and Signal-to-Noise Ratio (SNR) thresholds.

## Project Overview

This project analyses GNSS satellite observations to understand signal quality and determine whether satellite observations are suitable for communication.

It uses two important parameters:

- **Satellite Elevation:** Minimum elevation angle of 10°.
- **Signal-to-Noise Ratio (SNR):** Minimum SNR of 40 dB.

The project classifies observations into communication-ready and not-ready categories and generates graphical visualizations to study signal behaviour.

## Objectives

- Analyse GNSS satellite elevation measurements.
- Evaluate satellite SNR values.
- Apply elevation and SNR threshold conditions.
- Classify observations based on communication readiness.
- Visualize signal quality using Python graphs.
- Summarize overall communication readiness statistics.

## Technologies Used

- Python
- Google Colab
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib

## Analysis Parameters

| Parameter | Threshold |
|---|---:|
| Satellite Elevation | ≥ 10° |
| SNR | ≥ 40 dB |
| Total Observations | 40,960 |

## Project Results

| Metric | Result |
|---|---:|
| Total Valid Observations | 40,960 |
| Elevation ≥ 10° | 33,513 |
| SNR ≥ 40 dB | 31,629 |
| Ready for Communication | 29,370 |
| Not Ready | 11,590 |
| Overall Ready Percentage | 71.7% |
| Overall Not Ready Percentage | 28.3% |

## Graphical Analysis

### 1. Satellite Elevation Analysis
![Elevation Analysis](graphs/01_elevation_analysis.png)

### 2. Satellite SNR Analysis
![SNR Analysis](graphs/02_snr_analysis.png)

### 3. Communication Readiness Analysis
![Communication Readiness](graphs/03_communication_readiness.png)

### 4. SNR vs Elevation Analysis
![SNR vs Elevation](graphs/04_snr_vs_elevation.png)

## Overall Results

![Overall Results](results/overall_results.png)

## Project Structure

```text
GNSS-Satellite-Signal-Quality-Monitoring/
│
├── GNSS-Signal-Quality-Monitoring/
│   ├── GNSS_Signal_Quality_Analysis.py
│   └── GNSS_Signal_Quality_Analysis.ipynb
│
├── graphs/
│   ├── 01_elevation_analysis.png
│   ├── 02_snr_analysis.png
│   ├── 03_communication_readiness.png
│   ├── 04_snr_vs_elevation.png
│   └── 05_ready_satellite_observations.png
│
├── results/
│   └── overall_results.png
│
├── README.md
└── requirements.txt
```

## How to Run

1. Clone or download this repository.
2. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

3. Open the Jupyter Notebook using Google Colab or Jupyter Notebook.
4. Run the cells to perform the GNSS signal analysis and generate visualizations.

Alternatively, execute the Python script:

```bash
python GNSS-Signal-Quality-Monitoring/GNSS_Signal_Quality_Analysis.py
```

Ensure the input dataset is available at the location expected by the code.

## Conclusion

The project demonstrates a threshold-based approach to GNSS satellite communication readiness analysis. By evaluating satellite elevation and SNR values together, it identifies suitable observations and provides graphical insights into satellite signal quality.

