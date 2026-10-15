# harbor-sdk

Python client for Harbor Financial's partner API: check a loan's status and take repayments on a borrower's behalf.

```
pip install harbor-sdk
```

```python
from harbor_sdk import Client

client = Client(api_key="...")
client.loans.get("ln_8F2K")          # status, balance, next due date
client.payments.create("ln_8F2K", amount="250.00", method="ach")
```

Docs: https://harbor-financial.github.io/harbor-sdk/ · Licence: MIT
