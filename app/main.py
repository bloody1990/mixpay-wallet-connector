from fastapi import FastAPI

from app.routes import internal, wallets

# from mixpay_telemetry.otel_impl import configure_opentelemetry
# from mixpay_telemetry.prometheus_endpoint import router as metrics_router

app = FastAPI(title="MixPay Wallet Connector", version="1.3.0")
# configure_opentelemetry("mixpay-wallet-connector")
app.include_router(wallets.router, prefix="/v1")
app.include_router(internal.router, prefix="/v1")
# app.include_router(metrics_router)


@app.get("/health")
def health():
    return {"status": "healthy", "service": "mixpay-wallet-connector", "telemetry": "otel+prometheus"}
