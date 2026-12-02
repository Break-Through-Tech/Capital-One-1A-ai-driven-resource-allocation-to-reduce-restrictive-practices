# Capital One 1A: AI-Driven Resource Allocation to Reduce Restrictive Practices

## Project Overview

This project is part of the **Break Through Tech AI Studio** in collaboration with **Capital One**.

Our team is exploring how data and machine learning can be used to better understand patterns in restrictive practices and school resource availability.

The goal of the project is to investigate relationships between school characteristics, available resources, and restrictive-practice outcomes in order to support more informed and equitable resource allocation decisions.


## Problem Statement

Restrictive practices, including practices such as seclusion, may vary across schools and districts based on a variety of factors.

At the same time, schools differ in characteristics such as:

- Student enrollment
- Staffing levels
- Counseling resources
- Special education populations
- Available school resources
- District characteristics

Our project aims to analyze these factors and identify patterns that may help inform how resources could be allocated to reduce unnecessary restrictive practices.


## Dataset

The project uses publicly available school-level data from the **Civil Rights Data Collection (CRDC)**, a biennial survey administered by the U.S. Department of Education. The CRDC covers public schools and districts nationwide and includes information on student enrollment, school characteristics, staffing, educational programs, discipline, and restraint and seclusion.

We are working with the following collection years:

| School Year |
|---|
| 2021–22 |
| 2020–21 |
| 2017–18 |
| 2015–16 |

Files are downloaded as CSVs from [Data.gov](https://catalog.data.gov/dataset/civil-rights-data-collection-crdc). Variable definitions differ by year, so each collection's data definitions and documentation should be reviewed before analysis. Additional CRDC background is available from the [U.S. Department of Education CRDC page](https://www.ed.gov/laws-and-policy/civil-rights-laws/civil-rights-data-collection-crdc/civil-rights-data).

Known limitations include missing or suppressed values, differences in reporting across schools and years, and the observational nature of the data. Findings should be interpreted as associations, not as evidence that a particular resource or intervention causes a reduction in restrictive practices.


## Project Goals

The project focuses on:

1. Understanding the project problem and relevant stakeholders
2. Auditing and organizing available datasets
3. Cleaning and preprocessing project data
4. Engineering meaningful school and resource-related features
5. Conducting exploratory data analysis (EDA) and baseline analyses
6. Building and evaluating models that identify schools likely to report seclusion
7. Tuning those models and presenting the findings through an interactive dashboard

## Team members 

| Name | Github Handle |
| -- | -- |
| Adhya Reddy Putta | @adhya-putta |
| Aurelia Sindhunirmala | @aureliasindhu |
| Huy Vu Bui | @vuhuybui |
| Juan Gavilanes | @juanseb510 |
| Sofia Felan | @sfelan968 |

## Research Questions

Our analysis will explore questions such as:

- What school characteristics are associated with differences in restrictive-practice outcomes?
- How do restrictive-practice rates vary across schools or districts?
- Are school resource levels associated with restrictive-practice patterns?
- Which resource-related variables appear most relevant to restrictive-practice outcomes?
- How can raw counts be normalized to allow fairer comparisons between schools of different sizes?
- Which variables may be useful for future predictive modeling or resource-allocation analysis?

These questions may evolve as we learn more about the available data.


# Milestones

| Milestone | Focus | Status |
|---|---|---|
| **1 — Data Exploration & Preparation** | Problem scope, data audit, cleaning all four CRDC years, EDA | Complete (Nov 5) |
| **2 — Predictive Modeling** | Baseline model for any reported seclusion | Complete (Nov 18) |
| **3 — Model Improvement & Final Presentation** | Model tuning, feature engineering, final slides and dashboard | **In progress** |

## Current milestone: Model Improvement & Final Presentation

| Task | Description | Owner | Target Date | Status |
|---|---|---|---|---|
| **Task #6 — Presentation hook & outline** | Draft the presentation story and outline. | @juanseb510 | Nov 8 | Done |
| **Task #7 — Presentation dashboard** | Build the interactive model dashboard ([live app](https://crdc-seclusion-models.streamlit.app/)). | @aureliasindhu | Nov 8 | Done |
| **Task #8 — Model tuning** | Tune the baseline models. | @vuhuybui | Nov 15 | Open |
| **Task #9 — Feature engineering** | Engineer features based on the model-tuning results. | @sfelan968 | Nov 22 | Open |
| **Task #10 — Finalize presentation slides & dashboard** | Finish the slides and dashboard for the final presentation. | @adhya-putta | Nov 27 | Open |

## Completed milestones

### Milestone 1 — Data Exploration & Preparation

| Task | Description | Completed |
|---|---|---|
| **Task #1 — Define problem scope and success metrics** | Challenge goals, stakeholders, research questions, scope and success metrics. | Sep 15 |
| **Task #2 — Audit and organize available data** | Data sources, variables, useful fields and data-quality issues ([audit](docs/data_audit.md), [dictionary](docs/data_dictionary.md)). | Oct 7 |
| **Task #3 — Clean datasets** | One cleaning script or notebook per year (2015–16, 2017–18, 2020–21, 2021–22), all producing the same 50-column school table. | Oct 28 – Nov 5 |
| **Task #4 — EDA** | Seclusion patterns, target definition and feature shortlist for each year ([findings](docs/eda/)). | Oct 28 |
| **Task #5 — September findings** | Summary of the key early findings. | Oct 14 |

### Milestone 2 — Predictive Modeling

| Task | Description | Completed |
|---|---|---|
| **Task #5 — Build baseline model** | Six baseline models predicting whether a school reports any seclusion, with district-grouped CV and a later-year test ([results](docs/modeling/README_baseline.md)). | Nov 18 |

Individual tasks are tracked as **GitHub Issues** and managed through our **GitHub Project board**.


# Data Analysis Workflow

Our workflow:

```text
Problem Definition
        ↓
Data Audit
        ↓
Data Cleaning & Preprocessing (4 CRDC years)
        ↓
EDA & Feature Shortlist
        ↓
Baseline Models
        ↓
Model Tuning & Feature Engineering   ← current
        ↓
Final Presentation & Dashboard
```

## Interactive model dashboard

Explore completed experiments, compare models and training years, inspect calibration
and missingness, and pin a result for presentations. See [dashboard setup and updates](dashboard/README.md).

```bash
python -m pip install -r dashboard/requirements.txt
python -m streamlit run dashboard/app.py
```

**Live app: [crdc-seclusion-models.streamlit.app](https://crdc-seclusion-models.streamlit.app/)**

The hosted app shows every view except school-level predictions, which need the trained
models and cleaned data on your own machine. It deploys from the `main` branch of the fork
`AureliaSindhu/Capital-One-1A-ai-driven-resource-allocation-to-reduce-restrictive-practices`; see [deployment](dashboard/README.md#share-with-the-team)
for how it picks up new results.
