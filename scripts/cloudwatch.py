import boto3
from datetime import datetime, timedelta, timezone

# 🚨 IMPORTANT: Replace this placeholder with your real EC2 Instance ID
INSTANCE_ID = "i-09c301083324c170b" 

cloudwatch = boto3.client(
    "cloudwatch", 
    region_name="ap-south-1"
)


now_utc = datetime.now(timezone.utc)

response = cloudwatch.get_metric_statistics(
    Namespace="AWS/EC2",
    MetricName="CPUUtilization",
    Dimensions=[
        {
            "Name": "InstanceId",
            "Value": INSTANCE_ID
        }
    ],
    # Expanded window to 20 minutes to catch 5-minute interval metrics reliably
    StartTime=now_utc - timedelta(minutes=20),
    EndTime=now_utc,
    Period=300,
    Statistics=["Average"]
)

if response["Datapoints"]:
    latest = sorted(response["Datapoints"], key=lambda x: x["Timestamp"])[-1]
    cpu = latest["Average"]
    print("CPU Utilization :", round(cpu, 2), "%")
else:
    print("No Metrics Available")
