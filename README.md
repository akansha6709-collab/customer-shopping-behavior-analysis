# Customer Shopping Behavior Analysis

End-to-end analysis of 3,900 retail purchases to understand what drives customer spending, loyalty and subscriptions.

**Tools:** Python (pandas) · SQL Server · Power BI

<img width="1387" height="740" alt="dashboard" src="https://github.com/user-attachments/assets/fc35cd99-127f-4ab1-a598-4ab4ba294e65" />

## Business Problem
A retail company wanted to understand how customers shop across demographics, categories and channels, and which factors (discounts, reviews, seasons, payment methods) drive purchases and repeat buying.

## What I Did
- **Python:** filled 37 missing review ratings with the median of each product category, standardised column names, created `age_group` and `purchase_frequency_days`, and dropped `promo_code_used` (identical to `discount_applied`)
- **SQL Server:** answered 10 business questions, including revenue by gender, customer segmentation (new / returning / loyal), top products per category and subscriber vs non-subscriber spend
- **Power BI:** built an interactive dashboard with filters for subscription, gender, category and shipping type

## Key Insights
- Men generated 68% of revenue ($157,890 vs $75,191 from women), about twice as much.
- Only 27% of customers are subscribers (1,053 of 3,900), and they spend about the same per purchase as non-subscribers ($59.49 vs $59.87). The subscription is not increasing spend.
- 80% of customers are Loyal (3,116), 18% Returning (701) and only 2% New (83). The business depends on repeat customers and attracts very few new ones.
- Repeat buyers (more than 5 purchases) subscribe at the same rate as everyone else (958 of 3,476, about 28%). Loyalty is not turning into subscriptions.
- Young Adults bring the most revenue ($62,143) and Seniors the least ($55,763), but the gap is only about 11%. Age is not a strong driver of spending.
- 839 customers used a discount and still spent above the average purchase amount. Hats, Sneakers and Coats are bought on discount almost half the time.
- Express shipping customers spend only slightly more than Standard ($60.48 vs $58.46).

## Recommendations
- **Rework the subscription offer.** Subscribers don't spend more, so the current benefits aren't valuable enough. Test a stronger offer (for example, free express shipping or member-only discounts) with an A/B test.
- **Target the 2,518 repeat buyers who haven't subscribed.** They already shop often, so they are the easiest group to convert.
- **Invest in new-customer acquisition.** Only 2% of customers are new, which is a long-term growth risk.
- **Review discounts on Hats, Sneakers and Coats.** Nearly half their sales are discounted, so check whether those discounts are needed.

## Files
| File | Description |
|---|---|
| `analysis.py` | Data cleaning and feature engineering |
| `business_queries.sql` | 10 SQL business questions |
| `customer_behavior_dashboard.pbix` | Power BI dashboard |
| `Customer_Shopping_Behavior.pdf` | Summary slides |
