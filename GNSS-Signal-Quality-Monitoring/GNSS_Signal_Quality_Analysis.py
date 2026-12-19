# ================================================================
# SATELLITE COMMUNICATION LINK ANALYSIS
# ADVANCED COMMUNICATION LAB
#
# GNSS RAW DATA
#
# BLUE   = GOOD / CONDITION SATISFIED
# ORANGE = BELOW THRESHOLD / CONDITION NOT SATISFIED
#
# ELEVATION THRESHOLD = 10 degrees
# SNR THRESHOLD       = 40 dB
#
# DATA GROUPING = EVERY 5,000 OBSERVATIONS
# ================================================================


# ------------------------------------------------
# 1. IMPORT LIBRARIES
# ------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Libraries imported successfully!")


# ------------------------------------------------
# 2. UPLOAD CSV FILE
# ------------------------------------------------

from google.colab import files

print("Please select your GNSS CSV file...")

uploaded = files.upload()

# Automatically take the uploaded file name
file_name = list(uploaded.keys())[0]

print("\nFile uploaded successfully!")
print("File name:", file_name)


# ------------------------------------------------
# 3. READ CSV FILE
# ------------------------------------------------

data = pd.read_csv(file_name)

print("\nData loaded successfully!")
print("Number of records:", len(data))

print("\nColumn names:")
print(data.columns.tolist())

print("\nFirst 10 rows of raw data:")
display(data.head(10))


# ------------------------------------------------
# 4. CREATE TIME COLUMN
# ------------------------------------------------

data["Time"] = (
    data["Hour"].astype(str).str.zfill(2)
    + ":"
    + data["Min"].astype(str).str.zfill(2)
    + ":"
    + data["Sec"].astype(str).str.zfill(2)
)

print("\nTime column created successfully.")


# ------------------------------------------------
# 5. CONVERT IMPORTANT COLUMNS TO NUMBERS
# ------------------------------------------------

data["Elevation"] = pd.to_numeric(
    data["Elevation"], errors="coerce"
)

data["Azimuth"] = pd.to_numeric(
    data["Azimuth"], errors="coerce"
)

data["SNR"] = pd.to_numeric(
    data["SNR"], errors="coerce"
)


# ------------------------------------------------
# 6. REMOVE INVALID DATA
# ------------------------------------------------

data = data.dropna(
    subset=["PRN", "Elevation", "Azimuth", "SNR"]
).copy()

data.reset_index(drop=True, inplace=True)

print("\nValid records after cleaning:", len(data))


# ------------------------------------------------
# 7. SET COMMUNICATION THRESHOLDS
# ------------------------------------------------

ELEVATION_THRESHOLD = 10
SNR_THRESHOLD = 40


# ------------------------------------------------
# 8. CHECK ELEVATION CONDITION
# ------------------------------------------------

data["Elevation_OK"] = (
    data["Elevation"] >= ELEVATION_THRESHOLD
)


# ------------------------------------------------
# 9. CHECK SNR CONDITION
# ------------------------------------------------

data["SNR_OK"] = (
    data["SNR"] >= SNR_THRESHOLD
)


# ------------------------------------------------
# 10. COMMUNICATION READINESS
# ------------------------------------------------

data["Communication_Ready"] = (
    data["Elevation_OK"] &
    data["SNR_OK"]
)


# ------------------------------------------------
# 11. LINK STATUS
# ------------------------------------------------

data["Link_Status"] = "NOT READY"

data.loc[
    data["Communication_Ready"],
    "Link_Status"
] = "READY FOR COMMUNICATION"

data.loc[
    data["Elevation_OK"] &
    (~data["SNR_OK"]),
    "Link_Status"
] = "WEAK SIGNAL"

data.loc[
    (~data["Elevation_OK"]),
    "Link_Status"
] = "SATELLITE BELOW 10 DEG"


# ------------------------------------------------
# 12. DISPLAY COMMUNICATION ANALYSIS
# ------------------------------------------------

print("\nCommunication Analysis:")

display(
    data[
        [
            "Time",
            "PRN",
            "Elevation",
            "Azimuth",
            "SNR",
            "Link_Status"
        ]
    ].head(20)
)


# ================================================================
# 13. GROUP DATA EVERY 5,000 OBSERVATIONS
# ================================================================

BIN_SIZE = 5000

data["Group"] = data.index // BIN_SIZE


# Create group labels

group_labels = []

for group in sorted(data["Group"].unique()):

    start = group * BIN_SIZE

    end = min(
        start + BIN_SIZE,
        len(data)
    )

    group_labels.append(
        f"{start//1000}k-{end//1000}k"
    )


# ------------------------------------------------
# COLORS
# ------------------------------------------------

GOOD_COLOR = "blue"
BAD_COLOR = "orange"


# ================================================================
# 14. ELEVATION ANALYSIS
# ================================================================

elevation_summary = (
    data.groupby("Group")["Elevation_OK"]
    .agg(
        Good_Percentage=lambda x: x.mean() * 100,
        Good_Count="sum",
        Total_Count="count"
    )
)

elevation_summary["Below_10_Percentage"] = (
    100 - elevation_summary["Good_Percentage"]
)


plt.figure(figsize=(15, 7))

x = np.arange(len(elevation_summary))

elevation_good = (
    elevation_summary["Good_Percentage"]
)

elevation_bad = (
    elevation_summary["Below_10_Percentage"]
)


plt.bar(
    x,
    elevation_good,
    color=GOOD_COLOR,
    label="Elevation ≥ 10°"
)

plt.bar(
    x,
    elevation_bad,
    bottom=elevation_good,
    color=BAD_COLOR,
    label="Elevation < 10°"
)


for i in range(len(x)):

    good = elevation_good.iloc[i]
    bad = elevation_bad.iloc[i]

    if good > 5:

        plt.text(
            i,
            good / 2,
            f"{good:.1f}%",
            ha="center",
            va="center",
            fontsize=9
        )

    if bad > 5:

        plt.text(
            i,
            good + bad / 2,
            f"{bad:.1f}%",
            ha="center",
            va="center",
            fontsize=9
        )


plt.xticks(x, group_labels)

plt.yticks(
    np.arange(0, 101, 10)
)

plt.ylim(0, 100)

plt.xlabel(
    "Observation Range (5,000 observations/group)"
)

plt.ylabel(
    "Percentage of Observations (%)"
)

plt.title(
    "Satellite Elevation Analysis - Every 5,000 Observations"
)

plt.grid(
    axis="y",
    alpha=0.3
)

plt.legend()

plt.tight_layout()

plt.show()


# ================================================================
# 15. SNR ANALYSIS
# ================================================================

snr_summary = (
    data.groupby("Group")["SNR_OK"]
    .agg(
        Good_Percentage=lambda x: x.mean() * 100,
        Good_Count="sum",
        Total_Count="count"
    )
)

snr_summary["Below_40_Percentage"] = (
    100 - snr_summary["Good_Percentage"]
)


plt.figure(figsize=(15, 7))

x = np.arange(len(snr_summary))

snr_good = (
    snr_summary["Good_Percentage"]
)

snr_bad = (
    snr_summary["Below_40_Percentage"]
)


plt.bar(
    x,
    snr_good,
    color=GOOD_COLOR,
    label="SNR ≥ 40 dB"
)

plt.bar(
    x,
    snr_bad,
    bottom=snr_good,
    color=BAD_COLOR,
    label="SNR < 40 dB"
)


for i in range(len(x)):

    good = snr_good.iloc[i]
    bad = snr_bad.iloc[i]

    if good > 5:

        plt.text(
            i,
            good / 2,
            f"{good:.1f}%",
            ha="center",
            va="center",
            fontsize=9
        )

    if bad > 5:

        plt.text(
            i,
            good + bad / 2,
            f"{bad:.1f}%",
            ha="center",
            va="center",
            fontsize=9
        )


plt.xticks(x, group_labels)

plt.yticks(
    np.arange(0, 101, 10)
)

plt.ylim(0, 100)

plt.xlabel(
    "Observation Range (5,000 observations/group)"
)

plt.ylabel(
    "Percentage of Observations (%)"
)

plt.title(
    "Satellite SNR Analysis - Every 5,000 Observations"
)

plt.grid(
    axis="y",
    alpha=0.3
)

plt.legend()

plt.tight_layout()

plt.show()


# ================================================================
# 16. COMMUNICATION READINESS
# ================================================================

readiness_summary = (
    data.groupby("Group")["Communication_Ready"]
    .agg(
        Ready_Percentage=lambda x: x.mean() * 100,
        Ready_Count="sum",
        Total_Count="count"
    )
)

readiness_summary["Not_Ready_Percentage"] = (
    100 - readiness_summary["Ready_Percentage"]
)


plt.figure(figsize=(15, 7))

x = np.arange(len(readiness_summary))

ready_values = (
    readiness_summary["Ready_Percentage"]
)

not_ready_values = (
    readiness_summary["Not_Ready_Percentage"]
)


plt.bar(
    x,
    ready_values,
    color=GOOD_COLOR,
    label="Ready for Communication"
)

plt.bar(
    x,
    not_ready_values,
    bottom=ready_values,
    color=BAD_COLOR,
    label="Not Ready"
)


for i in range(len(x)):

    ready = ready_values.iloc[i]
    not_ready = not_ready_values.iloc[i]

    if ready > 5:

        plt.text(
            i,
            ready / 2,
            f"{ready:.1f}%",
            ha="center",
            va="center",
            fontsize=9
        )

    if not_ready > 5:

        plt.text(
            i,
            ready + not_ready / 2,
            f"{not_ready:.1f}%",
            ha="center",
            va="center",
            fontsize=9
        )


plt.xticks(x, group_labels)

plt.yticks(
    np.arange(0, 101, 10)
)

plt.ylim(0, 100)

plt.xlabel(
    "Observation Range (5,000 observations/group)"
)

plt.ylabel(
    "Percentage of Observations (%)"
)

plt.title(
    "Satellite Communication Readiness - Every 5,000 Observations"
)

plt.grid(
    axis="y",
    alpha=0.3
)

plt.legend()

plt.tight_layout()

plt.show()


# ================================================================
# 17. SNR VS ELEVATION
# ================================================================

ready_data = data[
    data["Communication_Ready"]
]

not_ready_data = data[
    ~data["Communication_Ready"]
]


plt.figure(figsize=(10, 7))


plt.scatter(
    not_ready_data["Elevation"],
    not_ready_data["SNR"],
    s=8,
    color=BAD_COLOR,
    alpha=0.45,
    label="Not Ready"
)


plt.scatter(
    ready_data["Elevation"],
    ready_data["SNR"],
    s=12,
    color=GOOD_COLOR,
    alpha=0.8,
    label="Ready for Communication"
)


plt.axvline(
    x=ELEVATION_THRESHOLD,
    color="black",
    linestyle="--",
    linewidth=2,
    label="Elevation = 10°"
)


plt.axhline(
    y=SNR_THRESHOLD,
    color="black",
    linestyle="--",
    linewidth=2,
    label="SNR = 40 dB"
)


plt.xlabel(
    "Elevation (degrees)"
)

plt.ylabel(
    "SNR (dB)"
)

plt.title(
    "Satellite Communication Link Quality"
)

plt.xlim(
    0,
    max(70, data["Elevation"].max() + 5)
)

plt.ylim(
    0,
    max(60, data["SNR"].max() + 5)
)

plt.grid(
    True,
    alpha=0.3
)

plt.legend()

plt.tight_layout()

plt.show()


# ================================================================
# 18. COMMUNICATION-READY OBSERVATIONS
# ================================================================

plt.figure(figsize=(14, 6))


plt.scatter(
    ready_data.index,
    ready_data["SNR"],
    s=12,
    color=GOOD_COLOR,
    label="Ready for Communication"
)


plt.axhline(
    y=SNR_THRESHOLD,
    color="black",
    linestyle="--",
    linewidth=2,
    label="SNR = 40 dB"
)


plt.xlabel(
    "Data Sample"
)

plt.ylabel(
    "SNR (dB)"
)

plt.title(
    "Communication-Ready Satellite Observations"
)

plt.ylim(
    0,
    max(60, data["SNR"].max() + 5)
)

plt.grid(
    True,
    alpha=0.3
)

plt.legend()

plt.tight_layout()

plt.show()


# ================================================================
# 19. OVERALL RESULTS
# ================================================================

total = len(data)

ready_count = data[
    "Communication_Ready"
].sum()

not_ready_count = (
    total - ready_count
)

elevation_good_count = data[
    "Elevation_OK"
].sum()

snr_good_count = data[
    "SNR_OK"
].sum()


ready_percentage = (
    ready_count / total * 100
)

not_ready_percentage = (
    not_ready_count / total * 100
)


print("\n")

print("=" * 70)

print(
    "       SATELLITE COMMUNICATION LINK ANALYSIS"
)

print("=" * 70)


print(
    "\nTotal valid observations:",
    total
)

print(
    "\nElevation >= 10 degrees:",
    elevation_good_count
)

print(
    "SNR >= 40 dB:",
    snr_good_count
)

print(
    "\nREADY FOR COMMUNICATION:",
    ready_count
)

print(
    "NOT READY:",
    not_ready_count
)

print(
    "\nOverall READY percentage:",
    round(ready_percentage, 2),
    "%"
)

print(
    "Overall NOT READY percentage:",
    round(not_ready_percentage, 2),
    "%"
)

print("=" * 70)


# ================================================================
# 20. PRN INFORMATION
# ================================================================

print(
    "\nNumber of unique PRNs:",
    data["PRN"].nunique()
)

print(
    "\nPRNs present in the dataset:"
)

print(
    data["PRN"].unique()
)


average_snr = (
    data.groupby("PRN")["SNR"]
    .mean()
    .sort_values(ascending=False)
)


print(
    "\nAverage SNR by satellite / PRN:"
)

display(average_snr)


# ================================================================
# 21. FINAL PROJECT CONCLUSION
# ================================================================

print("\n")

print("=" * 70)

print("""
PROJECT CONCLUSION

The GNSS raw data is analyzed using:

1. Elevation
2. SNR
3. Azimuth
4. PRN
5. Time

COMMUNICATION CRITERIA:

Elevation >= 10 degrees
AND
SNR >= 40 dB

COLOR REPRESENTATION:

BLUE   = Good / Condition satisfied
ORANGE = Poor / Condition not satisfied

GROUPING:

The complete dataset is divided into
groups of 5,000 observations.

For every 5,000 observations, the program
calculates:

1. Elevation condition percentage
2. SNR condition percentage
3. Communication readiness percentage

A communication-ready observation satisfies
both the elevation and SNR requirements.

NOTE:

This analysis identifies observations that
satisfy the selected communication-readiness
criteria. It does not claim that a satellite
is definitely transmitting communication data.
""")

print("=" * 70)
