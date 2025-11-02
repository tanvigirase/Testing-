from behave import when, then
import requests

BASE = "http://localhost:5000"

@when('I GET "{path}"')
def step_impl(context, path):
    context.response = requests.get(BASE + path)

@then('the response status should be {code:d}')
def step_impl(context, code):
    assert context.response.status_code == code
