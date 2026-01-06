
from fastapi import APIRouter, Request, Body
from app.services.data_services import load_dataset

router = APIRouter()

@router.post("/simulate")
async def simulate(request: Request, payload: dict = Body(...)):
    price_change = payload.get("priceChange", 0)
    cost_change = payload.get("costChange", 0)
    elasticity = payload.get("elasticity", 1.0)
    market_growth = payload.get("marketGrowth", 0)

    train = load_dataset("train.csv")

    def calc(rev_mult, prof_mult):
        revenue = train["Weekly_Sales"].sum() * rev_mult
        profit = train["Weekly_Sales"].mean() * prof_mult
        risk_score = "Medium" if abs(rev_mult-1)*100 + abs(prof_mult-1)*100 > 10 else "Low"
        decision_score = int(78 + (rev_mult-1)*100 - (prof_mult-1)*100)
        risk_factors = {"price": abs(rev_mult-1)*60, "elasticity": elasticity * 20, "market": market_growth * 2}
        return {
            "revenue": round(revenue, 2),
            "profit": round(profit, 2),
            "risk": risk_score,
            "decisionScore": decision_score,
            "riskFactors": risk_factors
        }

    # Base case
    base = calc(1 + price_change/100, 1 + cost_change/100)
    # Best case (optimistic)
    best = calc(1 + (price_change+5)/100, 1 + (cost_change+5)/100)
    # Worst case (pessimistic)
    worst = calc(1 + (price_change-5)/100, 1 + (cost_change-5)/100)

    risk_reward = {
        "safe": base["risk"] == "Low",
        "go": base["decisionScore"] > 80,
        "avoid": worst["risk"] == "High",
        "caution": best["risk"] == "Medium"
    }

    insights = {
        "marketTrends": "Stable growth expected.",
        "costAnalysis": "Cost reduction opportunities identified.",
        "growthOpportunities": "Expansion into new markets recommended."
    }

    return {
        "base": base,
        "best": best,
        "worst": worst,
        "riskReward": risk_reward,
        "insights": insights
    }
@router.get("/overview")
def scenario_overview():
    train = load_dataset("train.csv")

    revenue = train["Weekly_Sales"].sum()
    avg_sales = train["Weekly_Sales"].mean()

    return {
        "total_revenue": round(revenue, 2),
        "average_weekly_sales": round(avg_sales, 2),
        "records": len(train)
    }

@router.get("/sales-trend")
def sales_trend():
    train = load_dataset("train.csv")

    trend = (
        train.groupby("Date")["Weekly_Sales"]
        .sum()
        .reset_index()
        .tail(20)
    )

    return trend.to_dict(orient="records")
