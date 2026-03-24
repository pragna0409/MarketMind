def format_currency(value):
    if value is None: return "N/A"
    if value >= 1e12: return f"₹{value/1e12:.2f}T"
    if value >= 1e9: return f"₹{value/1e9:.2f}B"
    if value >= 1e7: return f"₹{value/1e7:.2f}Cr"
    if value >= 1e5: return f"₹{value/1e5:.2f}L"
    return f"₹{value:,.2f}"

def get_indicator_description(indicator):
    descriptions = {
        "Moving Average (MA)": "Shows the average price over a period. Helps identify the overall trend direction.",
        "RSI": "Measures the speed and change of price movements. Values above 70 are 'Overbought', below 30 are 'Oversold'.",
        "Bollinger Bands": "Shows price volatility. When bands widen, volatility is high. When they narrow, it's low.",
        "MACD": "Shows the relationship between two moving averages. Used to find momentum and trend reversals."
    }
    return descriptions.get(indicator, "Analyze stock trends using technical benchmarks.")

def get_plain_english_summary(info):
    """Generates a simple summary based on info dict."""
    name = info.get('longName', 'This company')
    sector = info.get('sector', 'its sector')
    price = info.get('currentPrice', 'N/A')
    change = info.get('regularMarketChangePercent', 0)
    
    summary = f"**{name}** is a major player in **{sector}**. "
    if price != 'N/A':
        sentiment = "up" if change > 0 else "down"
        summary += f"Currently, it's trading at **{format_currency(price)}**, which is {sentiment} **{abs(change):.2f}%** today. "
    
    pe = info.get('trailingPE')
    if pe:
        valuation = "fairly valued" if 15 < pe < 25 else ("expensive" if pe > 25 else "cheap")
        summary += f"Based on its earnings, the stock looks **{valuation}** (P/E: {pe:.1f})."
    
    return summary
