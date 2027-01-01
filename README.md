# Python SOLID Principles API

A small FastAPI application demonstrating the five SOLID principles through separate, runnable API modules. The examples use in-memory repositories and print operations to the console, so no database or external payment provider is required.

## Technology

- Python 3.14 or later
- FastAPI
- Pydantic
- Uvicorn
- uv for environment and dependency management

## Project Structure

```text
python-solid/
├── main.py
├── pyproject.toml
├── uv.lock
└── src/
    └── python_solid/
        ├── single_responsibility.py
        ├── open_closed.py
        ├── liskov_substitution.py
        ├── interface_segregation.py
        └── dependency_inversion.py
```

## Setup

### 1. Install uv

Follow the official uv installation instructions for Windows, then verify the installation:

```powershell
uv --version
```

### 2. Install dependencies

From the repository root:

```powershell
uv sync
```

## Run the API

```powershell
uv run uvicorn main:app --reload
```

Open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## API Examples

### Single Responsibility Principle

Place an order:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/orders/place_order" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"items":[{"price":10.0,"quantity":2},{"price":5.0,"quantity":1}],"email":"customer@example.com"}'
```

### Open/Closed Principle

Process a Stripe or PayPal payment:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/payments/pay/stripe/25" -Method Post
Invoke-RestMethod -Uri "http://127.0.0.1:8000/payments/pay/paypal/25" -Method Post
```

### Liskov Substitution Principle

Pay and optionally refund:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/liskov/pay/online/50" -Method Post
Invoke-RestMethod -Uri "http://127.0.0.1:8000/liskov/refund/online/50" -Method Post
Invoke-RestMethod -Uri "http://127.0.0.1:8000/liskov/refund/cod/50" -Method Post
```

The final request demonstrates that a non-refundable implementation is handled explicitly rather than through an unsafe common interface.

### Interface Segregation Principle

Send an OTP through the SMS service:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/interface/send_otp/customer%2B123/sms-code" -Method Post
```

### Dependency Inversion Principle

Retrieve a simulated user:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/dependency/users/42"
```

## SOLID Analysis

| Principle | Implementation | Analysis |
|---|---|---|
| Single Responsibility | `CalculatePrice`, `EmailService`, `OrderRepository`, and `OrderService` | Each class owns a distinct responsibility. `OrderService` coordinates the workflow without mixing calculation, persistence, and email behavior. |
| Open/Closed | `PaymentMethod` protocol with Stripe and PayPal implementations | New payment providers can be registered in the payment-method map without changing the route implementation. |
| Liskov Substitution | `Payment`, `RefundablePayment`, `OnlinePayment`, and `CODPayment` | Subtypes preserve the payment contract. Refund behavior is separated, and `CODPayment` is checked before a refund is attempted. |
| Interface Segregation | `EmailService`, `SMSService`, and `OtpService` | The OTP service receives only the SMS dependency it needs instead of depending on a large notification interface. |
| Dependency Inversion | `UserRepository` protocol and `MongoUserRepository` | The route depends on the repository abstraction. FastAPI's `Depends` provider selects the concrete implementation. |

## Current Limitations

- Console output replaces real payment, SMTP, and database integrations.
- The order repository keeps no persisted state.
- The API is a learning example rather than a production-ready service.
- Several route handlers use path parameters and may not validate unsupported values consistently.
- The Liskov example's base `Payment.pay` declaration is abstract, but it omits `self`; this is valid abstract API declaration syntax in the example but may be unclear and should be corrected to a normal instance method signature in a production implementation.
- There are no automated tests in the repository.

## Suggested Improvements

- Add pytest coverage for all route behavior and each SOLID example.
- Replace print statements and mock repositories with real services behind abstractions.
- Return HTTP 404 or 422 responses for unsupported payment methods and missing resources.
- Separate Pydantic transport models from domain models.
- Add configuration and structured logging.
- Add an application lifespan or dependency provider for reusable service instances.
- Introduce integration tests and a CI workflow.

## License

Add a project license before publishing or distributing the application.