from agent import run_agent

api_req = """
Endpoint: POST /users
Description: Create a new user
Validations:
- name cannot be empty
- email must be unique
Responses:
- 201 Created
- 400 Bad Request
- 409 Conflict
"""

output = run_agent(api_req)
print(output)
