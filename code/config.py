"""
Configuration module for Media Analytics Workshop.
Loads environment variables and provides defaults.
"""
import os
from dotenv import load_dotenv

load_dotenv()

GA4_PROPERTY_ID = os.getenv("GA4_PROPERTY_ID", "YOUR_PROPERTY_ID")
GOOGLE_APPLICATION_CREDENTIALS = os.getenv(
    "GOOGLE_APPLICATION_CREDENTIALS",
    "path/to/your/service-account.json"
)
