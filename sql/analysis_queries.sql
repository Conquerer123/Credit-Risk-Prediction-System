-- Portfolio Summary
SELECT
COUNT(*) AS Total_Customers,
AVG(Annual_Income) AS Average_Income,
AVG(Credit_Score) AS Average_Credit_Score,
AVG(Loan_Amount) AS Average_Loan
FROM loan_data;

--------------------------------------------------

-- Default Distribution

SELECT
Default,
COUNT(*) AS Customers
FROM loan_data
GROUP BY Default;

--------------------------------------------------

-- Occupation Wise Default

SELECT
Occupation,
COUNT(*) AS Customers,
SUM(CASE WHEN Default='Yes' THEN 1 ELSE 0 END) AS Defaults
FROM loan_data
GROUP BY Occupation;

--------------------------------------------------

-- Credit Score Analysis

SELECT
CASE
WHEN Credit_Score>=750 THEN 'Excellent'
WHEN Credit_Score>=650 THEN 'Good'
WHEN Credit_Score>=550 THEN 'Average'
ELSE 'Poor'
END AS Credit_Category,
COUNT(*) AS Customers
FROM loan_data
GROUP BY Credit_Category;

--------------------------------------------------

-- High Risk Customers

SELECT *
FROM loan_data
WHERE Credit_Score<600
AND Missed_Payments>=3
AND Previous_Default='Yes';