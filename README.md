# Cloud Resume Challenge (AWS)

A full-stack, serverless web application hosting my personal resume, built as part of the Cloud Resume Challenge.

**Live Site:** https://myresumeweb.amplify.app/

## Architecture Overview

- **Frontend:** Static HTML, CSS, and JavaScript hosted and continuously deployed via **AWS Amplify**.
- **Backend API:** A serverless API built with **AWS Lambda** and **Amazon API Gateway** (located in `/backend`) that tracks and returns the live visitor count.
- **Database:** **Amazon DynamoDB** table storing the page view counter.
- **CI/CD:** Automated deployment workflows configured through **AWS Amplify** (`amplify.yml`) and **GitHub Actions** (`.github/`) to test and deploy updates on push.

## Repository Structure

```text
├── .github/                  # GitHub Actions CI/CD workflows
├── backend/                  # Serverless backend code (Lambda functions & tests)
├── cloudresumefiles-main/    # Frontend HTML, CSS, and JS resume files
├── amplify.yml               # AWS Amplify build and deployment settings
└── README.md                 # Project documentation
```

## Key Features

- **Automated Frontend Deployment:** Pushes to the main branch automatically trigger AWS Amplify builds using `amplify.yml`.
- **Serverless Visitor Counter:** Real-time page view tracking powered by an event-driven Lambda backend and DynamoDB.
- **Backend CI/CD Pipeline:** Automated backend testing and deployment managed via GitHub Actions.
-
