https://gemini.google.com/app/07919cb35aa646f8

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

export LOCALSTACK_HOSTNAME=127.0.0.1
export AWS_ENDPOINT_URL=http://127.0.0.1:4566
export AWS_ACCESS_KEY_ID=test
export AWS_SECRET_ACCESS_KEY=test
export AWS_DEFAULT_REGION=us-east-1

cdklocal bootstrap aws://000000000000/us-east-1
cdklocal deploy

### Unset the Custom Endpoint Variables
unset AWS_ENDPOINT_URL
unset AWS_ENDPOINT_URL_S3


npm install -g aws-cdk aws-cdk-local
##cdklocal deploy --endpoint-url=http://localhost:4566
##npx aws-cdk-local deploy --endpoint-url=http://localhost:4566
```

### 4. Test Local Pipeline
```bash
python test_local_pipeline.py
```

## docker compose
# Stop and clean old container state
docker compose down -v

# Start clean container
docker compose up -d