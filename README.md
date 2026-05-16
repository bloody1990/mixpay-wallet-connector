# MixPay Wallet Connector

Python (FastAPI) service for connecting self-custody wallets (MetaMask, WalletConnect, hardware wallets) and submitting on-chain transfers.

## REST API

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| POST | `/v1/connections` | Register wallet connection |
| GET | `/v1/connections` | List connections for client |
| POST | `/v1/transfers` | Submit wallet transfer |
| DELETE | `/v1/connections/{id}` | Disconnect wallet |

Called by `mixpay-payments-api` via REST.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 5400
```
