# AWS Serverless Event Processing System

## Project Overview
A serverless application developed using AWS Lambda and Python. It processes event data and returns a structured JSON response without requiring server management.

## Technologies Used
- AWS Lambda
- Python
- AWS CloudWatch
- JSON

## Implementation
1. Created an AWS Lambda function.
2. Configured an existing AWS Academy Lab execution role (`LabRole`).
3. Developed a Python event handler.
4. Configured a custom test event.
5. Executed the function successfully.
6. Verified the execution logs using Amazon CloudWatch.

## Sample Input
```json
{
  "name": "Varshini",
  "task": "AWS Serverless Project"
}
```

## Result
- Execution status: Successful
- HTTP status code: 200
- Response: JSON
- Event processing: Successful

## Architecture
User → Test Event → AWS Lambda → Python Handler → JSON Response → CloudWatch Logs

## Security
The function used the existing AWS Academy Lab execution role. No custom IAM role was created.

## Author
Varshini Sowmithri  
B.Tech Computer Science and Engineering  
SR University

## Skills Demonstrated
AWS Lambda, Python, Serverless Computing, JSON, CloudWatch, Event Processing, AWS IAM.
