# Prerequisites Guide

## System Requirements

- Python 3.9 or higher
- Git
- 4GB RAM minimum
- Internet connection

## Google Cloud Setup

### 1. Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Note your Project ID

### 2. Enable GA4 Data API

1. In the Google Cloud Console, go to "APIs & Services" > "Library"
2. Search for "Google Analytics Data API"
3. Click "Enable"

### 3. Create Service Account

1. Go to "IAM & Admin" > "Service Accounts"
2. Click "Create Service Account"
3. Give it a name like "analytics-workshop"
4. Click "Create and Continue"
5. Skip the optional steps and click "Done"

### 4. Generate Service Account Key

1. Click on the service account you just created
2. Go to "Keys" tab
3. Click "Add Key" > "Create new key"
4. Select JSON and click "Create"
5. Save the JSON file securely

### 5. Set Up GA4 Property Access

1. Go to [Google Analytics](https://analytics.google.com/)
2. Go to Admin > Property Access Management
3. Click "+" > "Add users"
4. Enter the service account email (from the JSON file)
5. Give it "Viewer" permissions

## Python Environment Setup

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```
GOOGLE_APPLICATION_CREDENTIALS=path/to/your/service-account.json
GA4_PROPERTY_ID=your_property_id
```

## Verification

Run the verification script:

```bash
python scripts/verify_setup.py
```

This will check:
- Python version
- Required packages
- Google Cloud credentials
- GA4 property access

## Troubleshooting

### "Permission denied" errors
- Ensure the service account has access to the GA4 property
- Check that the GA4 Data API is enabled

### "Module not found" errors
- Make sure you're using the virtual environment
- Run `pip install -r requirements.txt` again

### "Invalid credentials" error
- Verify the path to your service account JSON file
- Ensure the JSON file is not corrupted
