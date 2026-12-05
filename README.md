# BSE India Live Market Dashboard

## Project Overview

A Flask web application that uses Selenium to fetch Top Gainers data from the BSE India website and display it in a market dashboard. Data is fetched when you use the dashboard's refresh button.

## Features

- Extracts live BSE Top Gainers data on request
- Displays security code, company name, LTP, and percentage change
- Searches loaded results by company name or security code
- Shows the timestamp of the most recent successful refresh
- Provides a refresh button with a loading indicator
- Presents results in a responsive dashboard UI

## Technology Stack

- Python
- Flask
- Selenium
- HTML, CSS, and JavaScript (in `templates/index.html`)

## Project Structure

```text
bse_live_scraper/
├── app.py
├── scraper.py
├── requirements.txt
├── README.md
├── dashboard.png
└── templates/
    └── index.html
```

## Installation and Setup

From the project directory, create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell prevents environment activation, you can install dependencies with `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` without activating it.

## How to Run

Start the Flask application from the project directory:

```powershell
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Select **Refresh BSE Data** to fetch and display the latest available records.

## Application Output

The screenshot shows the dashboard before its first data refresh.

![BSE India Live Market Dashboard](dashboard.png)

## Important Notes

- Data availability depends on the BSE India website, its accessibility, and the structure of its market-watch page.
- The scraper uses Selenium with Chrome. A compatible Chrome browser and Selenium-compatible driver setup are required.
- The Flask debug server is intended for local development, not production deployment.

## Future Improvements

- Add scheduled refreshes so data can update without a manual request.
- Store historical results to support comparisons over time.
- Add automated tests and production deployment configuration.
