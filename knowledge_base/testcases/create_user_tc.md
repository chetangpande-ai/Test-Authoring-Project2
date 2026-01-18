## Create User – Positive Scenario
Steps:
1. Send POST /users with valid name and email
Expected Result:
- Status code 201

## Create User – Duplicate Email
Steps:
1. Send POST /users with existing email
Expected Result:
- Status code 409
