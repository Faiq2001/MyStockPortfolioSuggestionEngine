# Test Cases for Stock Portfolio Suggestion Engine

## Setup Instructions

### Prerequisites
1. **Python Installation**: Ensure Python 3.8 or higher is installed  
   - Check version: Open a terminal and run: `python3 --version`  
   - The output should be `Python 3.x.x` where `x >= 8`

2. **Project Location**: Navigate to the project directory  
   - In the terminal, run:  
     `cd "/Users/spartan/Documents/285/New Stock"`

3. **Install Dependencies**: Install required Python packages  
   - In the same terminal, run:  
     `pip3 install -r requirements.txt`  
   - Wait until installation completes without errors.

4. **Start the Application**: Run the Streamlit app  
   - In the terminal, run:  
     `python3 -m streamlit run app.py`  
   - Wait for the message:  
     `"You can now view your Streamlit app in your browser."`  
   - Note the URL shown (typically `http://localhost:8501`).

5. **Open the Application in a Browser**  
   - Open Chrome, Firefox, or Safari.  
   - Go to the URL from the terminal (e.g., `http://localhost:8501`).  
   - Wait for the page to load.  
   - You should see the main title: **"Stock Portfolio Suggestion Engine"** at the top.

**Important Notes**:
- Keep the terminal window open. Closing it will stop the app.  
- A stable internet connection is **required** (the app fetches live stock prices).  
- If port 8501 is already in use, Streamlit will use another port. Always use the URL printed in the terminal.

---

## Test Case 1: Minimum Investment Validation

**Objective**: Verify that the system enforces the minimum investment requirement of $5,000.00 USD.

**Pre-Conditions**:  
- Application is running and visible in the browser.

**Detailed Steps**:
1. Look at the **left sidebar** of the application.  
2. Locate the section titled **"Investment Parameters"**.  
3. Find the input labeled **"Investment Amount (USD)"**.  
4. Click inside the input field.  
5. Select any existing value (Ctrl+A or Cmd+A) and press Delete/Backspace.  
6. Type: `4999.00` (four thousand nine hundred ninety-nine).  
7. Press Enter or click anywhere outside the field.  
8. Look immediately below the input field.  
9. Scroll down in the sidebar to the **"Create Portfolio"** button.  
10. Try to click the **"Create Portfolio"** button.

**Expected Results**:
- A **red error message** appears under the input field:  
  `Minimum investment is $5,000.00 USD`  
- The **"Create Portfolio"** button is **disabled** (cannot be clicked).  
- Selecting one or more strategies **does not** enable the button while the amount is below $5,000.

**Pass Criteria**:
- Amounts below $5,000 always show the error message.  
- "Create Portfolio" button is disabled for invalid amounts.  
- The error message clearly mentions `$5,000.00 USD` as the minimum.

---

## Test Case 2: Single Strategy Portfolio Creation

**Objective**: Verify portfolio creation with a single investment strategy, including proper stock mapping and allocation.

**Pre-Conditions**:  
- Application is running.  
- No portfolio should currently be displayed (refresh the page or restart the app if needed).

**Detailed Steps**:
1. In the **sidebar**, under "Investment Parameters", click inside **"Investment Amount (USD)"**.  
2. Enter: `10000.00` (ten thousand dollars).  
3. Press Enter.  
4. Verify a **green message** appears below the input: `"Valid investment amount"`.  
5. Scroll down to **"Select Investment Strategies"**.  
6. Check (select) **only** the strategy **"Index Investing"**.  
7. Make sure no other strategies are checked.  
8. Scroll to the bottom of the sidebar.  
9. Confirm the **"Create Portfolio"** button is enabled (not grayed out).  
10. Click **"Create Portfolio"**.  
11. Wait for the spinner **"Creating portfolio and fetching stock data..."** to finish (5–15 seconds).  
12. After it completes, look for the success message **"Portfolio created successfully!"**.  
13. Scroll down in the main content area until you see the section **"Your Portfolio"** and **"Portfolio Summary"**.  
14. Scroll further to the **"Portfolio Breakdown"** table.

**Expected Results**:
- A portfolio is created successfully with no errors.  
- In **"Selected Investment Strategies"**, only **Index Investing** is shown.  
- The **Portfolio Breakdown** table shows **exactly 3 stocks**:
  - `VTI` – Vanguard Total Stock Market ETF  
  - `IXUS` – iShares Core MSCI Total Intl Stk  
  - `ILTB` – iShares Core 10+ Year USD Bond
- For each stock row:
  - **Allocated Amount** is about **$3,333.33** (total ≈ $10,000).  
  - **Current Price** is a positive, non-zero value.  
  - **Shares** is an integer (whole number).  
  - **Current Value** = Shares × Current Price (matches the calculation).
- Below the table:
  - A **pie chart** titled **"Fund Allocation by Stock"** with 3 slices.  
  - A **bar chart** titled **"Current Value by Stock"** with 3 bars.

**Pass Criteria**:
- Correct stocks appear for Index Investing.  
- All prices are > $0.00.  
- Funds are divided equally among all 3 stocks (within rounding).  
- Both charts render correctly with 3 data points.

---

## Test Case 3: Dual Strategy Portfolio Creation

**Objective**: Verify that selecting 2 strategies produces a combined portfolio with all corresponding stocks and equal fund allocation.

**Pre-Conditions**:  
- Application is running.  
- Any existing portfolio has been cleared (click "Create New Portfolio" at the bottom if visible).

**Detailed Steps**:
1. In the sidebar, enter `15000.00` as the **Investment Amount (USD)**.  
2. Confirm the **"Valid investment amount"** message appears.  
3. In **"Select Investment Strategies"**:  
   - Check **"Ethical Investing"**.  
   - Check **"Growth Investing"**.  
4. Ensure **only** these two strategies are selected.  
5. Scroll down and click **"Create Portfolio"**.  
6. Wait for data loading to finish and for the success message.  
7. In the main area, view the **Selected Investment Strategies** section.  
8. Scroll to the **Portfolio Breakdown** table.

**Expected Results**:
- **Selected Investment Strategies** lists both **Ethical Investing** and **Growth Investing**.  
- The **Portfolio Breakdown** table shows **6 unique stocks**:
  - Ethical Investing: `AAPL`, `ADBE`, `NSRGY`  
  - Growth Investing: `MSFT`, `GOOGL`, `AMZN`
- Each stock’s **Allocated Amount** is about **$2,500.00** (`$15,000 ÷ 6`).  
- All **Current Price** values are > $0.00.  
- Shares are whole numbers.  
- Charts (allocation pie and bar) have 6 data points.

**Pass Criteria**:
- All 6 stocks are present and unique.  
- Total allocated ≈ $15,000.  
- Both strategies are clearly shown.  
- Charts correctly represent all 6 stocks.

---

## Test Case 4: Investment Optimizer Feature (Display Only)

**Objective**: Verify that the Investment Optimizer suggests an amount, shows efficiency metrics, and explains leftover cash.

**Pre-Conditions**:  
- Application is running.  
- No portfolio needs to be created.

**Detailed Steps**:
1. Refresh the browser page to start from a clean state.  
2. In the sidebar, set the **Investment Amount (USD)** to `5100.00`.  
3. Confirm the **"Valid investment amount"** message appears.  
4. Under **"Select Investment Strategies"**, check **"Quality Investing"** (only this one).  
5. Below the strategies, find the button **"Get Optimal Investment Suggestion"**.  
6. Click **"Get Optimal Investment Suggestion"**.  
7. Wait for the spinner **"Calculating optimal investment amount..."** to finish (5–10 seconds).  
8. Observe the **Investment Optimizer Suggestion** section that appears.

**Expected Results**:
- A header labeled **"Investment Optimizer Suggestion"** appears in the sidebar.  
- Two columns of metrics are shown:
  - Column 1:
    - **Suggested Amount** (a dollar value, e.g., $6,100.00)  
    - **Leftover Cash** (positive amount, usually lower than original leftover)
  - Column 2:
    - **Investment Efficiency** (e.g., 94.3%)  
    - **Actual Invested** (e.g., $5,754.00)
- If the optimizer improves efficiency over the original amount:
  - A green success message appears:  
    `"This suggestion reduces leftover cash by $X.XX"`  
    where X is the saved leftover cash.

**Pass Criteria**:
- Optimizer runs without errors.  
- Suggested amount, leftover cash, efficiency, and actual invested are all displayed.  
- When improvement is possible, a message shows how much leftover cash is reduced.

---

## Test Case 5: Portfolio Value Refresh (Real-time Updates)

**Objective**: Verify that the portfolio can be refreshed to update prices and recalculate total value.

**Pre-Conditions**:  
- Application is running.  
- A portfolio already exists (you can use the portfolio from Test Case 2 or 3).

**Detailed Steps**:
1. If no portfolio is visible, create one using Test Case 2 (Index Investing, $10,000).  
2. Once the portfolio is visible, note the **Actual Invested** value and the **Portfolio Breakdown** prices.  
3. Scroll to the bottom of the page to find the button **"Refresh Portfolio Value"**.  
4. Click **"Refresh Portfolio Value"**.  
5. Wait for the spinner **"Refreshing stock prices..."** to complete (5–10 seconds).  
6. Observe:
   - The success message that shows the updated current value.  
   - Any changes in the **Actual Invested** value.  
   - Any changes in the individual **Current Price** and **Current Value** values in the table.

**Expected Results**:
- Spinner appears while prices are being fetched.  
- After refresh:
  - A success message appears: `"Portfolio value updated! Current value: $X,XXX.XX"`.  
  - The overall portfolio value may increase or decrease.  
  - Individual stock prices in the table may change.  
  - The portfolio summary metrics are updated accordingly.

**Pass Criteria**:
- The refresh button works without errors.  
- Market values update and propagate through the summary and breakdown.  
- New portfolio value equals the sum of shares × updated prices for all stocks.

---

## Test Case 6: 5-Day Portfolio History with Automatic Backfill

**Objective**: Verify that the app can backfill and display a 5-day portfolio history for the current portfolio.

**Pre-Conditions**:  
- Application is running.  
- A new portfolio will be created for this test.

**Detailed Steps**:
1. If a portfolio is currently displayed, click **"Create New Portfolio"** at the bottom.  
2. In the sidebar, enter **`12000.00`** as the investment amount.  
3. Select **"Growth Investing"** as the strategy.  
4. Click **"Create Portfolio"**.  
5. Wait for:
   - The creation spinner to complete.  
   - The secondary spinner **"Loading historical data for previous days..."** to complete.  
6. Look for a success message indicating that **X day(s) of historical data** were loaded.  
7. Scroll to the section **"Portfolio Performance History"**.  
8. Under **"5-Day Performance Analysis"**, observe:
   - The **Key Metrics** for 5 Days Ago Value, Current Value, and 5-Day Performance.  
9. Expand the **"Daily Performance Table"**.  
10. Review:
    - Dates.  
    - Portfolio Value for each date.  
    - Daily Change and Change % columns.  
11. Look at the **line chart** titled **"Portfolio Value Trend - 'If You Invested 5 Days Ago'"**.

**Expected Results**:
- A message like `"Loaded X day(s) of historical data!"` appears (X usually between 2 and 4).  
- The history table:
  - Contains between 3 and 5 rows.  
  - Shows different dates in chronological order.  
  - Shows different portfolio values for each date.  
  - Shows daily and percentage changes (except for the first row).  
- The line chart:
  - Plots each day’s value.  
  - Shows a dashed reference line at the initial investment amount.  
  - Colors the trend line green for gains or red for losses.  
  - Includes percentage annotations near points where the change is noticeable.

**Pass Criteria**:
- The backfill process completes without errors.  
- At least 3 distinct dates and values are shown.  
- Chart and table accurately reflect the history.

---

## Test Case 7: Strategy Selection Validation (0, 1, 2, 3+ Strategies)

**Objective**: Validate that only 1 or 2 strategies can be selected, and improper selections are blocked.

**Pre-Conditions**:  
- Application is running.  
- No portfolio must be in the process of being created.

**Detailed Steps**:

**Scenario A – 0 strategies selected**  
1. Set **Investment Amount (USD)** to `6000.00`.  
2. Ensure **no** strategies are checked.  
3. Observe the message below the strategy section.  
4. Check whether the **"Create Portfolio"** button is enabled or disabled.

**Scenario B – 1 strategy selected**  
5. Check only **"Ethical Investing"**.  
6. Observe any validation messages.  
7. Check the state of the **"Create Portfolio"** button.

**Scenario C – 2 strategies selected**  
8. Check both **"Ethical Investing"** and **"Index Investing"**.  
9. Ensure no error or warning messages are shown.  
10. Check that **"Create Portfolio"** remains enabled.

**Scenario D – 3 strategies selected**  
11. Check **"Ethical Investing"**, **"Index Investing"**, and **"Quality Investing"**.  
12. Observe the validation message that appears.  
13. Check whether the **"Create Portfolio"** button is enabled or disabled.

**Expected Results**:
- Scenario A:  
  - Warning message: `"Please select at least one investment strategy"`.  
  - **"Create Portfolio"** button is **disabled**.
- Scenario B:  
  - No validation error.  
  - **"Create Portfolio"** button is **enabled**.
- Scenario C:  
  - Still no validation error.  
  - **"Create Portfolio"** button is **enabled**.
- Scenario D:  
  - Error message: `"Please select maximum 2 investment strategies"`.  
  - **"Create Portfolio"** button is **disabled**.

**Pass Criteria**:
- The correct messages and button states appear for 0, 1, 2, and 3+ selected strategies.  
- The grader cannot create a portfolio unless 1 or 2 strategies are selected.

---

## Test Case 8: Portfolio Breakdown – Stock Information and Calculations

**Objective**: Verify that the portfolio breakdown shows correct stock information, and that value calculations are accurate.

**Pre-Conditions**:  
- Application is running.

**Detailed Steps**:
1. In the sidebar, enter `7500.00` as the investment amount.  
2. Select the **"Ethical Investing"** strategy.  
3. Click **"Create Portfolio"** and wait for completion.  
4. Scroll to **"Portfolio Breakdown"**.  
5. In the table, confirm that there are **3 rows**, one for each of: `AAPL`, `ADBE`, `NSRGY`.  
6. For each row, review:
   - **Stock** (ticker).  
   - **Description** (text describing why it fits the strategy).  
   - **Allocated Amount** (around $2,500.00 each).  
   - **Current Price** (positive, non-zero).  
   - **Shares** (integer).  
   - **Current Value**.
7. Choose one stock (e.g., `AAPL`) and manually calculate:  
   `Shares × Current Price` = ?  
8. Compare your manual calculation with the **Current Value** shown.  
9. Sum **Allocated Amount** values for all 3 stocks.  
10. Compare the sum with the original investment amount ($7,500.00).  
11. Sum all **Current Value** values and compare with the **Actual Invested** or **Current Portfolio Value** in the summary.

**Expected Results**:
- Exactly 3 rows in the table.  
- All descriptions are relevant to ethical investing.  
- All current prices > $0.00.  
- All shares are whole numbers.  
- For each stock:  
  `Current Value = Shares × Current Price` (matches exactly).  
- Sum of Allocated Amounts ≈ $7,500.00 (within a few cents).  
- Sum of Current Values ≈ portfolio value displayed in the portfolio summary.

**Pass Criteria**:
- Table content matches expectations (correct stocks, prices, and calculations).  
- No row has incorrect arithmetic.  
- Totals are consistent with the summary.

---

## Test Case 9: Portfolio History Chart and Performance Evaluation

**Objective**: Verify that the historical chart and performance summary correctly reflect 5-day performance.

**Pre-Conditions**:  
- Application is running.  
- A portfolio has already been created and history backfilled (e.g., from Test Case 6).

**Detailed Steps**:
1. Create a new portfolio if needed:  
   - Investment amount: `11000.00`  
   - Strategy: **"Quality Investing"**  
   - Click **"Create Portfolio"** and wait for history loading to complete.  
2. Scroll to **"Portfolio Performance History"**.  
3. Review the line chart titled **"Portfolio Value Trend - 'If You Invested 5 Days Ago'"**.  
4. Confirm that:
   - The x-axis is labeled **Date**.  
   - The y-axis is labeled **Value (USD)**.  
   - Data points are connected with a line and markers.  
   - A dashed horizontal line marks the **initial investment**.  
5. Scroll down to **"Performance Summary"**.  
6. Confirm two metrics:
   - **5-Day Change** (amount and percentage).  
   - **vs Initial Investment** (amount and percentage).  
7. Read the **Investment Evaluation** info text just below.

**Expected Results**:
- The chart:
  - Plots 3–5 points (one per day).  
  - Shows a visible variation in values over time (unless the market is extremely flat).  
  - Has a dashed line at `$11,000.00` marking the initial investment.  
  - Line color indicates profit/loss (green for gain, red for loss).
- Performance Summary:
  - Shows the change from the earliest to the latest history point.  
  - Shows how the latest value compares to the original investment.
- Investment Evaluation:
  - States clearly if the portfolio would have been **profitable** or shown a **loss** over the last 5 days.  
  - Includes a sentence describing change from `$X` to `$Y` with the percentage move.

**Pass Criteria**:
- Chart renders correctly without errors.  
- Summary numbers match the history data.  
- Evaluation text matches whether the latest value is above or below the initial investment.

---

## Test Case 10: Create New Portfolio and State Reset

**Objective**: Verify that the "Create New Portfolio" function clears previous data and allows creating a different portfolio cleanly.

**Pre-Conditions**:  
- At least one portfolio has already been created (use any of the earlier test cases).

**Detailed Steps**:
1. With an existing portfolio displayed, scroll to the bottom of the main content area.  
2. Click the button **"Create New Portfolio"**.  
3. Wait for the page to refresh.  
4. Verify:
   - The main area no longer shows the previous portfolio summary or breakdown.  
   - The welcome/info message and **Available Investment Strategies** section are visible again.  
5. In the sidebar:
   - Choose a **different** investment amount (e.g., `9000.00`).  
   - Select a **different** strategy (e.g., "Value Investing").  
6. Click **"Create Portfolio"**.  
7. Verify that a new portfolio is created with the new amount and strategy.

**Expected Results**:
- After clicking **"Create New Portfolio"**:
  - Previous portfolio details (summary, breakdown, charts) disappear.  
  - The UI returns to the initial state with instructions and strategy expanders.  
- After creating the new portfolio:
  - Portfolio summary shows the new investment amount (e.g., $9,000.00).  
  - Strategy section lists the new strategy used.  
  - Breakdown and charts reflect the new portfolio, not the old one.

**Pass Criteria**:
- Old portfolio state does not bleed into the new portfolio.  
- Grader can create multiple distinct portfolios in a single session without confusion.

---

## Additional Notes for Graders

### Testing Environment
- **Browser**: Use a modern browser (Chrome, Firefox, Safari).  
- **Internet**: Required for real-time stock prices.  
- **Time**: Each test case usually takes 1–3 minutes; allow ~20–25 minutes total.  
- **Data**: Stock prices are live and will differ over time; small differences are expected.

### Common Issues and Solutions
- **Prices show $0.00**  
  - Wait 5–10 seconds and click **Refresh Portfolio Value**.  
  - Check your internet connection.
- **History not loading immediately**  
  - This is normal when first creating a portfolio; wait 10–15 seconds.  
- **Flat line in the history chart**  
  - Possible if prices did not move much in the last few days; verify that dates are different.
- **Slow loading**  
  - API calls sometimes take several seconds; this is expected.
- **Portfolio not creating**  
  - Ensure investment amount is at least $5,000.  
  - Ensure exactly 1 or 2 strategies are selected.  
  - Confirm that the app is still running in the terminal.

### Success Criteria
- All 10 test cases pass without crashes or unhandled errors.  
- The app remains responsive throughout testing.  
- Data shown (prices, allocations, history) is reasonable given market fluctuations.  
- Visualizations (charts, tables, metrics) render correctly and update when expected.

---

**End of Test Cases**


