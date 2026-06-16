# Building a Media Analytics Platform from Scratch

A hands-on workshop for building a media analytics platform using Python, GA4 Data API, and modern data tools.

## Workshop Overview

- **Duration**: 90 minutes
- **Level**: Intermediate
- **Prerequisites**: Python 3.9+, basic knowledge of data analysis

## What You'll Learn

1. Setting up a GA4 Data API connection
2. Building a data pipeline for media analytics
3. Creating interactive dashboards with Streamlit
4. Implementing data quality checks

## Quick Start

### Prerequisites

1. Python 3.9 or higher
2. Google Cloud account with GA4 access
3. Git

### Setup

```bash
# Clone the repository
git clone https://github.com/turkuvaz-ai/media-analytics-workshop.git
cd media-analytics-workshop

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up Google Cloud credentials
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/service-account.json"
```

### Run the Workshop

1. Start with `notebooks/01_data_connection.ipynb`
2. Follow the Jupyter notebooks in order
3. Run the Streamlit dashboard: `streamlit run code/dashboard.py`

## Workshop Structure

- `notebooks/` - Jupyter notebooks with step-by-step exercises
- `code/` - Python scripts and utilities
- `slides/` - Presentation slides
- `guides/` - Setup and prerequisites guides

## License

MIT License - See [LICENSE](LICENSE) for details.
