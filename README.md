# Modern AWS Data & Cloud Engineering Local Workspace

This repository contains a full setup for developing and testing AWS Cloud, Data Engineering, and Serverless architectures locally using Docker, LocalStack, and AWS CDK.

## Quick Start Instructions

### 1. Start Local Cloud Infrastructure (LocalStack)
```bash
docker compose up -d
```

### 2. Set Up Python Environment
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Deploy CDK Infrastructure to Local Emulator
```bash
export AWS_ACCESS_KEY_ID="mock_key"
export AWS_SECRET_ACCESS_KEY="mock_secret"
export AWS_DEFAULT_REGION="us-east-1"

npm install -g aws-cdk aws-cdk-local
cdklocal deploy --endpoint-url=http://localhost:4566
##npx aws-cdk-local deploy --endpoint-url=http://localhost:4566
```

### 4. Test Local Pipeline
```bash
python test_local_pipeline.py
```
