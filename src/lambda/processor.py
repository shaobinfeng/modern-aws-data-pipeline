import json
import pandas as pd

def handler(event, context):
    print("Received event:", json.dumps(event))
    
    # Sample Data Processing using Pandas
    raw_data = {
        "id": [1, 2, 3, 4], 
        "status": ["SUCCESS", "FAILED", "SUCCESS", "PENDING"],
        "value": [100.50, 0.00, 250.75, 45.10]
    }
    df = pd.DataFrame(raw_data)
    
    # Data transformation / filtering
    filtered_df = df[df['status'] == 'SUCCESS']
    total_val = filtered_df['value'].sum()
    
    return {
        "statusCode": 200,
        "processed_records": len(filtered_df),
        "total_successful_value": total_val,
        "status": "COMPLETED"
    }
