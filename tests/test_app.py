import pytest
from decimal import Decimal
from app import app, ACCOUNTS, BENEFICIARIES, TRANSACTIONS

@pytest.fixture()
def client():
    app.config.update(TESTING=True, SECRET_KEY="test-secret")
    ACCOUNTS["1002003001"]["balance"] = Decimal("25000.00")
    BENEFICIARIES.clear()
    TRANSACTIONS.clear()
    with app.test_client() as client:
        yield client

def login(client):
    return client.post("/login", data={"username":"testuser","password":"Password123!"}, follow_redirects=True)

def test_login_success(client):
    response = login(client)
    assert response.status_code == 200
    assert b"Available balance" in response.data

def test_login_invalid_credentials(client):
    response = client.post("/login", data={"username":"wrong","password":"wrong"}, follow_redirects=True)
    assert b"Invalid username or password" in response.data

def test_dashboard_requires_login(client):
    response = client.get("/dashboard")
    assert response.status_code == 302
    assert "/login" in response.location

def test_add_beneficiary(client):
    login(client)
    response = client.post("/beneficiaries", data={"name":"Demo Payee","account":"1234567890"}, follow_redirects=True)
    assert b"Beneficiary added" in response.data
    assert len(BENEFICIARIES) == 1

def test_reject_invalid_beneficiary_account(client):
    login(client)
    response = client.post("/beneficiaries", data={"name":"Demo Payee","account":"123"}, follow_redirects=True)
    assert b"10-digit account number" in response.data
    assert len(BENEFICIARIES) == 0

def test_successful_transfer(client):
    login(client)
    response = client.post("/transfer", data={"account":"1234567890","amount":"100.00"}, follow_redirects=True)
    assert b"Transfer completed successfully" in response.data
    assert len(TRANSACTIONS) == 1
    assert str(ACCOUNTS["1002003001"]["balance"]) == "24900.00"

def test_reject_transfer_above_balance(client):
    login(client)
    response = client.post("/transfer", data={"account":"1234567890","amount":"999999.00"}, follow_redirects=True)
    assert b"Insufficient balance" in response.data
    assert len(TRANSACTIONS) == 0

def test_logout_clears_session(client):
    login(client)
    response = client.get("/logout", follow_redirects=True)
    assert b"Login" in response.data
    assert client.get("/dashboard").status_code == 302
