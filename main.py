from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Currency Converter API")

# Exchange rates (fixed values in INR)
exchange_rates = {
    "USD": 90,
    "INR": 1,
    "EUR": 105
}

# Request validation using Pydantic
class CurrencyRequest(BaseModel):
    amount: float
    from_currency: str
    to_currency: str


@app.get("/")
def home():
    return {"message": "Currency Converter API is running!"}


@app.post("/convert")
def convert_currency(request: CurrencyRequest):

    from_currency = request.from_currency.upper()
    to_currency = request.to_currency.upper()

    if request.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="Amount must be greater than zero"
        )

    if from_currency not in exchange_rates:
        raise HTTPException(
            status_code=400,
            detail="Unsupported source currency"
        )

    if to_currency not in exchange_rates:
        raise HTTPException(
            status_code=400,
            detail="Unsupported target currency"
        )

    # Convert source currency to INR, then to target currency
    amount_in_inr = request.amount * exchange_rates[from_currency]

    converted_amount = amount_in_inr / exchange_rates[to_currency]

    return {
        "amount": request.amount,
        "from_currency": from_currency,
        "to_currency": to_currency,
        "converted_amount": round(converted_amount, 2)
    }
