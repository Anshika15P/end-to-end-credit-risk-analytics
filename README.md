Credit Risk Scoring System (Explainable Logistic Regression)
Overview
This project implements an explainable credit risk scoring system using the UCI Credit Card Default dataset. Instead of building a black-box default prediction model, the focus is on risk ranking, interpretability, and business usability, which are critical in real-world credit decisioning. The system estimates the probability of default (PD) using Logistic Regression, converts it into a risk score (0–100), and segments customers into actionable risk buckets.

Dataset
Source: UCI Credit Card Default Dataset
Records: ~30,000 customers
Target: default (whether the customer defaulted next month)
Key Inputs:
6 months of billing history
6 months of payment amounts
6 months of repayment delay status
The dataset represents a realistic but limited behavioral snapshot, which naturally constrains achievable model performance.

Feature Engineering (Behavior-Focused)
Rather than using raw monthly values, the model relies on behavioral aggregates and trends, including:
Credit utilization level and trend (recent vs long-term usage)
Payment consistency (missed payment frequency, payment-to-bill ratio)
Delinquency severity (average and maximum payment delay)
Spending volatility
Recent behavioral deterioration
NaN values arising from zero-usage customers (for example, 0/0 ratios) are handled explicitly and treated as low-risk behavior, not missing data.

Model Choice
Algorithm: Logistic Regression
Why Logistic Regression?
Interpretable coefficients
Regulatory-friendly and audit-ready
Stable ranking behavior
Suitable for scorecard-style systems
Advanced or black-box models were intentionally avoided to preserve transparency and explainability.

Evaluation Metric
Primary Metric: ROC-AUC
The model achieves an AUC of ~0.67, meaning it correctly ranks a randomly chosen defaulter higher than a non-defaulter about 67% of the time.
Accuracy is not used because:
The dataset is imbalanced
Credit decisions depend on ranking risk, not a single cutoff
False negatives (missing defaulters) are more costly than false positives

Risk Scoring & Segmentation
Risk Score: (1 − PD) × 100
Segments:
High Risk: score < 40
Medium Risk: score 40–70
Low Risk: score > 70
Validation shows strong separation in the highest-risk segment, where default rates exceed 45%, making the model operationally useful for rejection rules and early-warning strategies. Separation among lower-risk segments is weaker, which is expected given the limited depth of available data.

Business Interpretation
High Risk: Reject applications or route to collections / restructuring
Medium Risk: Monitor closely, restrict credit growth
Low Risk: Eligible for credit limit increases or cross-sell
The model is best suited as a baseline credit scorecard, not a final decision engine.

Limitations & Future Improvements
Limited to six months of coarse behavioral data
No income, tenure, or transaction-level features
Performance can be improved using:
WOE binning and scorecard formulation
Richer behavioral or transactional data
Policy-based cutoff optimization using expected loss

Key Takeaway
This project demonstrates how to build a realistic, explainable credit risk scoring system that prioritizes interpretability and business relevance over raw predictive metrics. The emphasis is on how credit models are evaluated and used in practice, not just how they are trained.
