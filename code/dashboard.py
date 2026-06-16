import streamlit as st
import pandas as pd
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import RunReportRequest, DateRange, Dimension, Metric
import os

st.set_page_config(page_title="Media Analytics Dashboard", layout="wide")

st.title("Media Analytics Dashboard")

# Sidebar for configuration
st.sidebar.header("Configuration")
property_id = st.sidebar.text_input("GA4 Property ID", "YOUR_PROPERTY_ID")

if st.sidebar.button("Load Data"):
    try:
        client = BetaAnalyticsDataClient()
        
        request = RunReportRequest(
            property=f'properties/{property_id}',
            date_ranges=[DateRange(start_date='30daysAgo', end_date='today')],
            dimensions=[Dimension(name='eventName')],
            metrics=[Metric(name='eventCount')]
        )
        
        response = client.run_report(request)
        
        # Convert to DataFrame
        data = []
        for row in response.rows:
            data.append({
                'Event': row.dimension_values[0].value,
                'Count': row.metric_values[0].value
            })
        
        df = pd.DataFrame(data)
        
        # Display metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Events", df['Count'].sum())
        col2.metric("Unique Events", len(df))
        col3.metric("Top Event", df.loc[df['Count'].idxmax()]['Event'] if len(df) > 0 else "N/A")
        
        # Display chart
        st.subheader("Event Distribution")
        st.bar_chart(df.set_index('Event'))
        
    except Exception as e:
        st.error(f"Error loading data: {e}")

st.info("Enter your GA4 Property ID and click 'Load Data' to see analytics.")
