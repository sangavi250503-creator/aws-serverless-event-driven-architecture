# aws-serverless-event-driven-architecture
Event-Driven Serverless Backend and Global Content Delivery using AWS Lambda, API Gateway, DynamoDB, EventBridge, S3, CloudFront and GitHub Actions
# Event-Driven Serverless Backend & Global Content Delivery

## Project Overview

Designed a serverless task management application
using AWS Lambda, API Gateway, DynamoDB,
EventBridge, SQS, Amazon S3, and CloudFront.

## Architecture

![Architecture Diagram](architecture/serverless-architecture.png)

## AWS Services

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon EventBridge
- Amazon SQS
- Amazon S3
- Amazon CloudFront

## Event Flow

1. User submits a task through API Gateway.
2. Lambda processes the request.
3. DynamoDB stores the task.
4. Lambda publishes a TaskCreated event.
5. EventBridge routes the event to SQS.
6. A second Lambda processes the queued event.

## Technologies

- Python
- AWS SAM
- AWS CloudFormation
- GitHub Actions
- GitHub

## CI Validation

GitHub Actions checks Python syntax and
AWS infrastructure templates ct Status

Infrastructure configuration validated successfully.

Note: AWS infrastructure has not been deployed.
