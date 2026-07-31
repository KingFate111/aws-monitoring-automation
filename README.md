# 🚀 AWS EC2 Monitoring Automation using Python (Boto3), CloudWatch & SNS

## 📌 Project Overview

This project demonstrates how to automate AWS EC2 monitoring using **Python**, **Boto3**, **Amazon CloudWatch**, and **Amazon SNS**.

The Python script retrieves the CPU Utilization metric of an EC2 instance using the CloudWatch API. If the CPU usage exceeds a predefined threshold, an email notification is automatically sent using Amazon SNS.

This project helps understand real-world DevOps monitoring and automation practices.

---

# 🏗 Architecture

```
                +----------------------+
                |      AWS EC2         |
                +----------+-----------+
                           |
                           |
                  CloudWatch Metrics
                           |
                           |
                           ▼
                  Python Script (Boto3)
                           |
          Get CPU Utilization from CloudWatch
                           |
                           ▼
                CPU > Configured Threshold ?
                    /                   \
                  Yes                    No
                   |                     |
                   ▼                     ▼
           Publish SNS Alert      Print Healthy Status
                   |
                   ▼
          Email Notification Sent
                   |
                   ▼
            DevOps Engineer
```

---

# 🎯 Project Objectives

- Monitor AWS EC2 CPU Utilization
- Learn CloudWatch API using Boto3
- Automate Monitoring using Python
- Send Email Alerts using Amazon SNS
- Understand AWS SDK Integration
- Prepare for Production Monitoring

---

# 🛠 Technologies Used

- AWS EC2
- Amazon CloudWatch
- Amazon SNS
- Python 3
- Boto3
- AWS CLI
- Linux (Ubuntu)

---

# 📦 AWS Services Used

| Service | Purpose |
|----------|----------|
| EC2 | Virtual Server |
| CloudWatch | Collect Monitoring Metrics |
| SNS | Send Email Alerts |
| IAM | AWS Authentication |
| AWS CLI | Configure Credentials |

---

# 📂 Project Structure

```
aws-monitoring-automation/

│── README.md
│── requirements.txt
│── .gitignore

├── scripts/
│   ├── monitor.py
│   ├── alert.py

├── logs/
│   └── performance.log

├── screenshots/
│   ├── cloudwatch-dashboard.png
│   ├── sns-email.png
│   ├── terminal-output.png
│   ├── cloudwatch-metrics.png

├── docs/
│   ├── architecture.png
│   ├── setup-guide.md

└── configs/
    └── config.py
```

---

# ⚙ Prerequisites

- AWS Account
- IAM User
- AWS CLI Installed
- Python 3 Installed
- Boto3 Installed

---

# 🔧 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/aws-monitoring-automation.git

cd aws-monitoring-automation
```

---

## Install Dependencies

```bash
pip install boto3
```

or

```bash
pip install -r requirements.txt
```

---

## Configure AWS CLI

```bash
aws configure
```

Enter

```
Access Key

Secret Key

Region

Output Format
```

---

# 📊 Monitoring Workflow

```
Python Script

↓

Connect to AWS

↓

CloudWatch API

↓

Retrieve CPU Utilization

↓

Check Threshold

↓

Generate Alert

↓

Amazon SNS

↓

Email Notification
```

---

# ▶ Running the Script

```bash
python3 monitor.py
```

Example Output

```
CPU Utilization : 18.25 %

Server Healthy
```

If CPU exceeds threshold

```
CPU Utilization : 82.63 %

High CPU Usage Detected

Sending Email Alert...

Notification Sent Successfully
```

---

# 📧 Amazon SNS Alert

When CPU Utilization exceeds the configured threshold

Python

↓

SNS Publish

↓

Email

↓

Administrator receives notification.

---

# 📈 Features

- Read EC2 CPU Utilization
- CloudWatch API Integration
- AWS SDK (Boto3)
- Automated Health Check
- Email Notifications
- Easy to Customize
- Beginner Friendly

---

# 📸 Screenshots

Include screenshots of:

- AWS EC2 Dashboard
- CloudWatch Metrics
- CloudWatch Graph
- SNS Topic
- Email Alert
- Terminal Output
- Python Script
- AWS CLI Configuration

---

# 📋 Sample Output

```
CPU Utilization : 12.34 %

Server Healthy
```

```
CPU Utilization : 75.62 %

Threshold Crossed

Publishing SNS Notification...

Email Sent Successfully
```

---

# 📚 Learning Outcomes

Through this project I learned

- AWS Monitoring Concepts
- CloudWatch Metrics
- AWS SDK (Boto3)
- Python Automation
- Amazon SNS
- AWS CLI Configuration
- Cloud Monitoring Workflow
- DevOps Automation

---

# 🚀 Future Improvements

- Monitor Memory Utilization
- Monitor Disk Usage
- Monitor Network Traffic
- Multiple EC2 Monitoring
- Slack Notifications
- Telegram Notifications
- Microsoft Teams Alerts
- CloudWatch Alarm Integration
- Lambda Automation
- Docker Container Monitoring
- Kubernetes Monitoring
- Grafana Dashboard Integration
- Store Metrics in Database

---

# 🧑‍💻 Author

**Fatebahadur Nandwanshi**

Senior Executive – Operations

Cloud Application Developer Trainer

Eduspark International Pvt Ltd

---

# ⭐ If you found this project useful, consider giving it a Star!
