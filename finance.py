symbols = ["VOO", "VXUS", "DGRO", "SCHD", "GPIQ", "GPIX", "AMLP", "IDVO", "VTI", "VUG", "META", "AAPL", "MSFT", "AMZN", "TSLA", "NVDA"]
amounts = [22, 47, 50, 0, 20, 58, 237, 194, 33, 32, 15, 5, 30, 6, 13, 35]
numbers = list(zip(symbols, amounts))
import yfinance as yf
df = yf.download(symbols, period="1d", interval="1m", progress=False)["Close"]
latest_prices = {
    symbol: round(df[symbol].dropna().iloc[-1], 2)
    if not df[symbol].dropna().empty
    else None
    for symbol in symbols
}

holdings = {
    symbol: {
        "shares": shares,
        "latest_price": latest_prices[symbol],
        "market_value": round(latest_prices[symbol] * shares, 2)
        if latest_prices[symbol] is not None
        else 0,
    }
    for symbol, shares in numbers
}

total_invested = round(sum(holding["market_value"] for holding in holdings.values()), 2)
print ( "Total investments")
for symbol, holding in holdings.items():
    percentage = (
        holding["market_value"] / total_invested * 100
        if total_invested
        else 0
    )
    latest_price = (
        f"${holding['latest_price']:,.2f}"
        if holding["latest_price"] is not None
        else "N/A"
    )
    print(
        f"{symbol}: {holding['shares']} shares @ {latest_price} "
        f"= ${holding['market_value']:,.2f} ({percentage:.2f}%)"
    )
print(f"Total Market Value: ${total_invested:,.2f}")

