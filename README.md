# Digital Preservation Services Analytics Dashboard

## Overview

The Digital Preservation Services (DPS) Analytics Dashboard is a multi-page web application that provides an overview of Digital Preservation Services activities, processing operations, preservation information, and research dataset metrics.

The dashboard brings together information from Google Sheets and locally maintained CSV data to present key performance indicators, charts, tables, and summary statistics.

The application is built with Python, Dash, Plotly, pandas, and Dash Bootstrap Components.

## Dashboard Features

The application includes the following pages:

### Home

Provides an overview of Digital Preservation Services activities, including key highlights, risk information, and preservation recommendations.

### Appraisal & Reappraisal

Presents appraisal and reappraisal information through three sections:

- **Overview:** Summary metrics and trends for appraisal activity.
- **Appraisal & Reappraisal:** Decisions and outcomes, including accepted and rejected datasets.
- **Preservation Question:** Responses to the preservation question, including yearly totals and response distributions.

### Processing & Storage

Provides information about processing activities, storage, and collections.

The page includes:

- **Overview:** Summary of processing and storage metrics.
- **Processing:** Dataset processing, completion, and reprocessing information.
- **Storage:** Storage capacity and usage trends.
- **Collections:** Collection-level information and statistics.

### Formats

Provides an overview of file format information and preservation classifications.

The page includes:

- **Overview:** Format-related statistics.
- **Format Levels:** Distribution of formats by preservation and risk levels.
- **Mapping:** Format information associated with Canadian Research Data Classification (CRDC) categories.

### Dataset Metrics

Provides information about the research datasets represented in the dashboard.

The page includes:

- **Overview:** Dataset metrics, geographic information, and dataset size distributions.
- **Field of Research:** Dataset distribution by field of research.
- **Funder Information:** Dataset information by funder.
- **Licenses:** Dataset license information.

### Metrics Info

Provides definitions and additional information about the metrics presented throughout the dashboard.

## Application Structure

```text
pres_res_dashboard/
├── app.py
├── environment.yml
├── README.md
├── LICENSE
├── CHANGELOG.md
├── assets/
│   ├── style.css
│   └── Screenshot 2026-08-10 at 20.12.05.png
├── callbacks/
│   ├── __init__.py
│   ├── appraisal_callbacks.py
│   ├── preservation_callbacks.py
│   └── processing_callbacks.py
├── components/
│   ├── appraisal_tabs/
│   ├── dataset_metrics_tabs/
│   ├── formats_tabs/
│   ├── processing_storage_tabs/
│   ├── cards.py
│   ├── charts.py
│   ├── footer.py
│   ├── tables.py
│   └── tabs.py
├── data/
│   └── Format - CRDC Mapping - Cross Tab.csv
├── pages/
│   ├── appraisal_dashboard.py
│   ├── dataset_metrics_dashboard.py
│   ├── formats_dashboard.py
│   ├── home.py
│   ├── metrics_info.py
│   └── processing_dashboard.py
└── utils/
    ├── __init__.py
    ├── calculations.py
    ├── config.py
    └── data_loader.py
```

### Application files

| File | Description |
|---|---|
| `app.py` | Initializes the Dash application, registers navigation, configures the main layout, and registers application callbacks. |
| `environment.yml` | Defines the Conda environment and application dependencies. |

### Pages

The `pages/` directory contains the individual dashboard pages. Each page defines its layout, loads the required data, and connects its tab navigation to the appropriate components.

### Components

The `components/` directory contains reusable interface elements and page-specific content.

- `appraisal_tabs/` contains components for appraisal, reappraisal, and preservation question reporting.
- `dataset_metrics_tabs/` contains components for dataset overview, field of research, funder, and license information.
- `formats_tabs/` contains components for format overview, preservation levels, and CRDC mapping.
- `processing_storage_tabs/` contains components for processing, storage, and collection reporting.
- `cards.py`, `charts.py`, and `tables.py` provide reusable presentation components.
- `footer.py` defines the application footer.
- `tabs.py` provides tab-related layout functionality.

### Callbacks

The `callbacks/` directory contains functions that respond to user interactions and update dashboard content.

- `appraisal_callbacks.py` handles appraisal decision tab content.
- `preservation_callbacks.py` handles preservation question charts and metrics.
- `processing_callbacks.py` handles processing and storage dashboard updates.

### Utilities

The `utils/` directory contains data processing and shared application functionality.

- `data_loader.py` retrieves data from Google Sheets and prepares datasets for the dashboard.
- `calculations.py` contains functions for calculating dashboard metrics, summaries, percentages, trends, and group totals.
- `config.py` contains shared Plotly chart configuration settings.

### Assets

The `assets/` directory contains the application's static resources.

- `style.css` defines application styling, branding, layout, and visual presentation.
- The dashboard screenshot provides a visual reference for the application.

### Data

The `data/` directory contains locally maintained data files used by the dashboard.

- `Format - CRDC Mapping - Cross Tab.csv` provides format and CRDC mapping information used by the Formats page.

## Data Sources

The dashboard primarily retrieves its data from Google Sheets.

The `utils/data_loader.py` module defines the spreadsheet tabs and their corresponding Google Sheets identifiers (GIDs).

| Data source | Purpose |
|---|---|
| Processing and Storage | Annual processing, AIP, completion, and storage statistics. |
| Status and Backlog | Preservation recommendations and backlog information. |
| Appraisal and Reappraisal | Annual appraisal and reappraisal decisions. |
| Preservation Question | Responses to the preservation question, including Yes, No, Unsure, and No Response. |
| Format Levels | Format preservation and risk classifications. |
| Format Calculations | Format identification and associated statistics. |
| Dataset Metrics | Dataset information used for field of research, funder, license, and related reporting. |
| Dataset Size | Dataset size and file count information used to calculate distributions. |
| Collection Statistics | Collection-level processing and storage information. |

### Google Sheets configuration

The application uses a Google Sheets spreadsheet ID stored in an environment variable.

The `data_loader.py` module reads this value using `python-dotenv`:

```python
SHEET_ID = os.getenv("SHEET_ID")
```

The application constructs CSV export URLs using the spreadsheet ID and the GID assigned to each data tab.

Create a `.env` file in the repository root:

```text
SHEET_ID=your_google_spreadsheet_id
```

Replace the example value with the spreadsheet ID used by the dashboard.

The spreadsheet must be accessible to the application when it retrieves the CSV exports. The current implementation does not configure Google API authentication; it reads the Google Sheets CSV export URLs directly.

**Important:** Do not commit the `.env` file or other credentials to the repository.

## Installation

### Prerequisites

- Miniforge or another Conda distribution.
- Access to the repository.
- A web browser.
- Access to the Google Sheets data source.

The application uses Conda to manage Python and its dependencies.

If Miniforge is not installed, download it from [conda-forge](https://conda-forge.org/download/).

### Clone the repository

```bash
git clone <repository-url>
cd pres_res_dashboard
```

### Configure the environment

Create a `.env` file in the repository root containing the Google Sheets spreadsheet ID:

```text
SHEET_ID=your_google_spreadsheet_id
```

### Create the Conda environment

The environment file defines the environment name as `dashboard`.

```bash
conda env create -f environment.yml
```

Activate the environment:

```bash
conda activate dashboard
```

To deactivate the environment:

```bash
conda deactivate
```

To remove the environment:

```bash
conda env remove -n dashboard
```

## Running the Application

From the repository root, with the Conda environment activated, run:

```bash
python app.py
```

The application runs locally using Dash's default port, `8050`.

Open the following address in a web browser:

```text
http://127.0.0.1:8050/
```

To stop the application, use `Ctrl+C` in the terminal.

## Data Processing and Calculations

The dashboard uses `utils/data_loader.py` to retrieve and prepare the source data.

The data loading process includes:

- Retrieving Google Sheets data as CSV files.
- Standardizing column names where required.
- Converting selected fields to numeric values.
- Preparing datasets for charting and reporting.
- Calculating dataset size ranges and file count ranges.
- Reshaping appraisal and reappraisal information for reporting.
- Calculating percentages for preservation question responses.

The `utils/calculations.py` module provides the calculations used by the dashboard, including:

- Processing totals and storage statistics.
- Storage trends.
- Appraisal and reappraisal totals and trends.
- Preservation question metrics.
- Format risk and preservation level counts.
- Preservation recommendation totals.
- Research classification group totals.
- Year-specific processing metrics.

These calculations are used by the individual pages and their components to display dashboard information.

## Dependencies

The Conda environment is defined in `environment.yml` and uses the `conda-forge` channel.

Key dependencies include:

- Python
- Dash
- Dash Bootstrap Components
- Dash AG Grid
- pandas
- NumPy
- Plotly
- Flask
- python-dotenv
- openpyxl

The environment file also specifies supporting packages and versions.

Use the supplied environment file to create the application environment rather than installing dependencies individually.

## Maintenance and Development

### Updating data sources

When updating the Google Sheets data:

- Preserve the existing spreadsheet tab names and identifiers where possible.
- Ensure column names remain consistent with the fields referenced in `data_loader.py`.
- Check that numeric fields contain values that can be converted to numbers.
- Verify that the source data contains the expected reporting periods.
- Review calculations if the structure or meaning of a source field changes.
- Test the relevant dashboard pages after updating the data.

When changing a spreadsheet tab or its GID, update the `SHEET_TABS` dictionary in `utils/data_loader.py`.

### Updating dashboard functionality

When modifying the application:

- Update the relevant page in `pages/` when changing page layouts or tab structures.
- Update the corresponding components when changing charts, tables, cards, or report content.
- Update `callbacks/` when adding or changing interactive behaviour.
- Update `utils/data_loader.py` when changing data retrieval or preparation.
- Update `utils/calculations.py` when changing metric calculations.
- Update `assets/style.css` when modifying the application appearance.
- Test the affected pages and interactions after making changes.

### Adding a new dashboard page

The application uses Dash Pages.

A new page should:

1. Be created as a Python module in `pages/`.
2. Register itself using `dash.register_page()`.
3. Define its page layout.
4. Load and prepare the data it requires.
5. Be added to the navigation configuration in `app.py`.

### Deployment considerations

The current application is configured to run locally with `debug=True` and Dash's development server.

Before deploying the application in a production environment:

- Disable debug mode.
- Configure an appropriate production server.
- Review host, port, and network access settings.
- Ensure the `.env` configuration is available in the deployment environment.
- Confirm that the Google Sheets data source is accessible.
- Review data access and privacy requirements.

## Limitations and Considerations

- The dashboard relies primarily on Google Sheets for its data.
- The application requires a valid `SHEET_ID` environment variable.
- Google Sheets data is retrieved through CSV export URLs rather than an authenticated Google API connection.
- The application expects specific spreadsheet tabs and column names.
- Changes to source spreadsheet structures may require corresponding changes to the data loader and calculations.
- Data is loaded when the relevant page or application module initializes; the current implementation does not provide a centralized scheduled refresh mechanism.
- The dashboard's calculations depend on the quality and completeness of the underlying source data.
- The local CRDC mapping CSV is maintained separately from the Google Sheets data source.
- The application does not currently include an automated test suite or centralized data validation process.
---

## License

This project is licensed under the MIT License. See `LICENSE` for details.

## Contact

Digital Preservation Services  
preservation@frdr-dfdr.ca

## Resources

- [Miniforge](https://conda-forge.org/download/)
- [Conda documentation](https://docs.conda.io/)
- [Dash documentation](https://dash.plotly.com/)
- [Dash Bootstrap Components](https://www.dash-bootstrap-components.com/)
- [Plotly documentation](https://plotly.com/python/)
- [pandas documentation](https://pandas.pydata.org/docs/)