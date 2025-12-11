# Test Cases for Stock Portfolio Suggestion Engine

## Setup Instructions

### Prerequisites
1. **Python Installation**: Ensure Python 3.8 or higher is installed
   - Check version: Open terminal and type `python3 --version`
   - Should display: `Python 3.x.x` (where x >= 8)

2. **Project Location**: Navigate to the project directory
   - Open terminal/command prompt
   - Navigate to the project folder (e.g., `cd "/Users/spartan/Documents/285/New Stock"`)

3. **Install Dependencies**: Install required Python packages
   - In terminal, type: `pip3 install -r requirements.txt`
   - Wait for installation to complete (may take 1-2 minutes)
   - Verify no errors appear

4. **Start Application**: Run the Streamlit application
   - In terminal, type: `python3 -m streamlit run app.py`
   - Wait for message: "You can now view your Streamlit app in your browser"
   - Note the URL shown (typically: `http://localhost:8501`)

5. **Open Browser**: Access the application
   - Open web browser (Chrome, Firefox, or Safari recommended)
   - Navigate to the URL shown in terminal (usually `http://localhost:8501`)
   - Wait for page to load completely
   - You should see: "📈 Stock Portfolio Suggestion Engine" as the main title

**Important Notes**:
- Keep the terminal window open while testing (closing it stops the application)
- Internet connection is REQUIRED (application fetches real-time stock prices)
- If port 8501 is busy, Streamlit will use the next available port (check terminal for actual URL)

---

## Test Case 1: Minimum Investment Validation

**Objective**: Verify that the system correctly enforces the $5,000 minimum investment requirement.

**Pre-Conditions**: Application is running and accessible in browser.

**Detailed Steps**:
1. Look at the left sidebar of the application
2. Locate the section titled "Investment Parameters"
3. Find the input field labeled "Investment Amount (USD)"
4. Click inside the input field to select it
5. Clear the current value (if any) by selecting all text (Ctrl+A or Cmd+A) and deleting
6. Type the value: `4999.00` (four thousand nine hundred ninety-nine dollars)
7. Press Enter or click outside the input field
8. Observe the message that appears directly below the input field
9. Look at the "Create Portfolio" button at the bottom of the sidebar
10. Try clicking the "Create Portfolio" button (if it appears clickable)

**Expected Results**:
- A red error message appears below the input field stating: **"Minimum investment is $5,000.00 USD"**
- The "Create Portfolio" button is **disabled** (grayed out, not clickable)
- Even if you check any investment strategy checkboxes, the button remains disabled
- The validation occurs immediately when you enter the amount

**Pass Criteria**: 
- System rejects amounts below $5,000 with clear error message
- "Create Portfolio" button is disabled when amount is invalid
- Error message is visible and clearly states the minimum requirement

**Verification**:
- [ ] Error message appears when entering $4,999.00
- [ ] Error message clearly states "$5,000.00 USD" minimum
- [ ] "Create Portfolio" button is disabled/grayed out
- [ ] Button cannot be clicked even if strategies are selected

---

## Test Case 2: Single Strategy Portfolio Creation

**Objective**: Test portfolio creation with a single investment strategy and verify correct stock/ETF mapping.

**Pre-Conditions**: Application is running, no portfolio currently displayed.

**Detailed Steps**:
1. In the left sidebar, locate "Investment Parameters" section
2. Find the "Investment Amount (USD)" input field
3. Click in the input field and enter: `10000.00` (ten thousand dollars)
4. Press Enter or click outside the field
5. Verify a green message appears: "Valid investment amount"
6. Scroll down in the sidebar to "Select Investment Strategies" section
7. Read the instruction: "Choose 1 or 2 strategies"
8. Locate the checkbox labeled "Index Investing"
9. Click the checkbox to select it (checkmark should appear)
10. Verify no error messages appear
11. Scroll to the bottom of the sidebar
12. Locate the red "Create Portfolio" button
13. Verify the button is enabled (red color, clickable)
14. Click the "Create Portfolio" button
15. Wait for spinner to appear: "Creating portfolio and fetching stock data..."
16. Wait for spinner to complete (may take 5-15 seconds)
17. Look for success message: "Portfolio created successfully!"
18. Scroll down to view the portfolio details

**Expected Results**:
- Portfolio is created successfully
- Main content area shows section titled "📊 Your Portfolio"
- Under "Selected Investment Strategies", you see: **✅ Index Investing**
- In "Portfolio Breakdown" section, a table displays with **exactly 3 stocks**:
  - **VTI** (Vanguard Total Stock Market ETF)
  - **IXUS** (iShares Core MSCI Total Intl Stk)
  - **ILTB** (iShares Core 10+ Year USD Bond)
- Each stock row shows:
  - Stock ticker symbol (VTI, IXUS, or ILTB)
  - Description (mentions Index Investing or ETFs)
  - Allocated Amount: approximately **$3,333.33** each (may vary slightly due to rounding)
  - Current Price: a real price value greater than $0.00
  - Shares: a whole number (integer, no decimals)
  - Current Value: shares × price
- Two charts are displayed below the table:
  - Pie chart titled "Fund Allocation by Stock" showing 3 slices (each approximately 33.3%)
  - Bar chart titled "Current Value by Stock" showing 3 bars

**Pass Criteria**: 
- Portfolio created without errors
- Exactly 3 stocks displayed for Index Investing strategy
- All stocks have valid prices (not $0.00)
- Funds allocated equally among the 3 stocks
- Charts display correctly with 3 data points

**Verification**:
- [ ] Count stocks in table (should be exactly 3)
- [ ] Verify stock tickers: VTI, IXUS, ILTB
- [ ] Check all prices are greater than $0.00
- [ ] Verify allocation amounts sum to approximately $10,000
- [ ] Confirm pie chart shows 3 slices
- [ ] Confirm bar chart shows 3 bars

---

## Test Case 3: Dual Strategy Portfolio Creation

**Objective**: Test portfolio creation with two investment strategies and verify all stocks are included.

**Pre-Conditions**: Application is running. If a portfolio exists, click "🔄 Create New Portfolio" button first.

**Detailed Steps**:
1. If a portfolio is displayed, locate and click the "🔄 Create New Portfolio" button (bottom of main content area)
2. Wait for page to reset (sidebar should be visible, no portfolio displayed)
3. In the sidebar, enter investment amount: `15000.00` (fifteen thousand dollars)
4. Verify green "Valid investment amount" message appears
5. Scroll to "Select Investment Strategies" section
6. Locate and click the checkbox for "Ethical Investing" (checkmark appears)
7. Locate and click the checkbox for "Growth Investing" (checkmark appears)
8. Verify both checkboxes are checked
9. Verify no error messages appear (should see no warnings)
10. Scroll to bottom of sidebar
11. Click the red "Create Portfolio" button
12. Wait for spinner: "Creating portfolio and fetching stock data..."
13. Wait for completion (may take 10-20 seconds as it fetches prices for multiple stocks)
14. Look for success message: "Portfolio created successfully!"
15. Scroll down to review portfolio

**Expected Results**:
- Portfolio created successfully
- Under "Selected Investment Strategies", you see **BOTH**:
  - ✅ Ethical Investing
  - ✅ Growth Investing
- Portfolio Breakdown table shows **6 stocks** (3 from each strategy):
  - From Ethical Investing: **AAPL, ADBE, NSRGY**
  - From Growth Investing: **MSFT, GOOGL, AMZN**
- Each stock allocated approximately **$2,500.00** ($15,000 ÷ 6 stocks = $2,500 each)
- All stocks have real current prices displayed (greater than $0.00)
- Pie chart shows 6 slices (one for each stock)
- Bar chart shows 6 bars (one for each stock)
- No duplicate stocks appear (each stock appears only once)

**Pass Criteria**: 
- Portfolio includes all stocks from both strategies
- Exactly 6 unique stocks displayed
- Funds allocated equally among all 6 stocks
- Both strategies are listed in "Selected Investment Strategies"
- Charts display 6 data points

**Verification**:
- [ ] Count stocks in table (should be exactly 6)
- [ ] Verify all 6 stock tickers are present: AAPL, ADBE, NSRGY, MSFT, GOOGL, AMZN
- [ ] Check allocation amounts sum to approximately $15,000
- [ ] Verify no duplicate stocks
- [ ] Confirm both strategies listed
- [ ] Confirm pie chart shows 6 slices
- [ ] Confirm bar chart shows 6 bars

---

## Test Case 4: Investment Optimizer Feature (Extra Feature)

**Objective**: Test the Investment Optimizer feature that suggests optimal investment amounts to minimize leftover cash.

**Pre-Conditions**: Application is running, no portfolio currently displayed.

**Detailed Steps**:
1. Refresh the browser page (F5) or click "Create New Portfolio" if portfolio exists
2. In the sidebar, enter investment amount: `5100.00` (five thousand one hundred dollars)
3. Verify green "Valid investment amount" message appears
4. Scroll to "Select Investment Strategies" section
5. Check **ONE** strategy: "Quality Investing" (click the checkbox)
6. **DO NOT** click "Create Portfolio" yet
7. Look for the button: **"💡 Get Optimal Investment Suggestion"** (below the strategy checkboxes)
8. Click the "💡 Get Optimal Investment Suggestion" button
9. Wait for spinner: "Calculating optimal investment amount..."
10. Wait for calculation to complete (may take 5-10 seconds)
11. Review the suggestion displayed

**Expected Results**:
- A blue info box appears with heading: "💡 **Investment Optimizer Suggestion**"
- The suggestion displays:
  - **Suggested Amount**: A dollar amount (may be $5,100 or different, e.g., $5,200, $5,150)
  - **Leftover Cash**: An amount in dollars (e.g., $310.26)
  - **Investment Efficiency**: A percentage (e.g., 94.8%)
  - **Actual Invested**: The amount that would actually be invested
- If a better amount is suggested (different from $5,100):
  - A green success box appears: "✅ This suggestion reduces leftover cash by $X.XX"
  - A button appears: **"✅ Use Suggested Amount"**
- If current amount is optimal:
  - Green message: "✅ Your current amount ($5,100.00) is already optimal!"
  - Shows leftover cash and efficiency

**Pass Criteria**: 
- Optimizer calculates and displays a suggestion
- Suggestion shows suggested amount, leftover cash, and efficiency
- If suggestion differs, "Use Suggested Amount" button appears
- Suggestion reduces leftover cash compared to original amount

**Verification**:
- [ ] Optimizer button works and displays suggestion
- [ ] Suggested amount is displayed
- [ ] Leftover cash is shown
- [ ] Investment efficiency percentage is displayed
- [ ] If suggestion differs, "Use Suggested Amount" button appears
- [ ] Suggestion shows improvement in leftover cash (if applicable)

---

## Test Case 5: Use Suggested Amount Feature

**Objective**: Test that the "Use Suggested Amount" button correctly updates the investment amount field.

**Pre-Conditions**: Application is running. Complete Test Case 4 first to get a suggestion.

**Detailed Steps**:
1. Follow steps 1-11 from Test Case 4 to get an optimizer suggestion
2. If suggestion shows a different amount than $5,100:
   - Note the "Suggested Amount" displayed (e.g., $6,000.00)
   - Look for the button: **"✅ Use Suggested Amount"**
   - Click the "✅ Use Suggested Amount" button
   - Wait for page to refresh/rerun (may take 1-2 seconds)
3. After page refreshes, look at the "Investment Amount (USD)" input field in the sidebar
4. Check the value displayed in the input field
5. Verify the green "Valid investment amount" message still appears
6. Scroll down and verify the strategy checkbox is still selected
7. Click "Create Portfolio" to verify the suggested amount works

**Expected Results**:
- When "Use Suggested Amount" is clicked:
  - Page refreshes/reruns automatically
  - Investment amount input field updates to show the suggested amount
  - The value in the field matches the suggested amount exactly
  - Green "Valid investment amount" message still appears
  - Strategy selection is preserved
- When "Create Portfolio" is clicked with updated amount:
  - Portfolio creates successfully
  - Portfolio summary shows "Investment Amount" matching the suggested amount
  - Leftover cash in portfolio matches the optimizer's predicted leftover cash

**Pass Criteria**: 
- "Use Suggested Amount" button appears when suggestion differs from current amount
- Button successfully updates the investment amount input field
- Updated amount persists and can be used to create portfolio
- Portfolio created with suggested amount matches optimizer's prediction

**Verification**:
- [ ] "Use Suggested Amount" button appears (when suggestion differs)
- [ ] Button is clickable
- [ ] Investment amount field updates after clicking button
- [ ] Updated amount matches suggested amount exactly
- [ ] Portfolio can be created with updated amount
- [ ] Portfolio shows correct investment amount

---

## Test Case 6: Portfolio Value Refresh and Real-time Updates

**Objective**: Verify that portfolio values can be refreshed to get updated stock prices.

**Pre-Conditions**: Application is running. A portfolio must be created first (use Test Case 2 or 3).

**Detailed Steps**:
1. Create a portfolio using Test Case 2 steps (or use existing portfolio):
   - Enter $8,000.00
   - Select "Value Investing" strategy
   - Click "Create Portfolio"
   - Wait for portfolio to load
2. Note the "Current Portfolio Value" in the Portfolio Summary section (top of main content)
3. Note the individual stock prices in the Portfolio Breakdown table
4. Write down or remember these values
5. Scroll down to find the button: **"🔄 Refresh Portfolio Value"** (near bottom of page, in a column layout)
6. Click the "🔄 Refresh Portfolio Value" button
7. Wait for spinner: "Refreshing stock prices..."
8. Wait for spinner to complete (may take 5-10 seconds)
9. Observe the updated values

**Expected Results**:
- Spinner appears: "Refreshing stock prices..."
- After refresh completes:
  - Success message appears: "Portfolio value updated! Current value: $X,XXX.XX"
  - The "Current Portfolio Value" metric updates (may increase or decrease)
  - Stock prices in the table may have changed
  - Portfolio value recalculates based on new prices
  - The page automatically refreshes to show updated values
- Values reflect current market prices (may differ from previous values)

**Pass Criteria**: 
- Refresh button works correctly
- Prices are fetched from the internet successfully
- Portfolio value updates accurately based on new prices
- Success message is displayed
- No errors occur during refresh

**Verification**:
- [ ] Refresh button is clickable
- [ ] Spinner appears when clicked
- [ ] Success message appears after refresh
- [ ] Portfolio value updates (may increase or decrease)
- [ ] Stock prices in table update
- [ ] New portfolio value = sum of (shares × updated_price) for all stocks

---

## Test Case 7: 5-Day Portfolio History with Automatic Backfill

**Objective**: Test the automatic 5-day portfolio history feature that shows "if you invested 5 days ago" performance.

**Pre-Conditions**: Application is running. Create a NEW portfolio for this test.

**Detailed Steps**:
1. If a portfolio exists, click "🔄 Create New Portfolio" button
2. Create a NEW portfolio:
   - Enter investment amount: `12000.00` (twelve thousand dollars)
   - Select "Growth Investing" strategy
   - Click "Create Portfolio"
   - Wait for portfolio creation
3. Look for message: "Loading historical data for previous days..."
4. Wait for message: "✅ Loaded X day(s) of historical data!" (where X is 2-4)
5. Scroll down to section: **"📈 Portfolio Performance History"**
6. Read the info box: "If you had created this portfolio 5 days ago..."
7. Review the "Key Metrics" section showing three columns:
   - "5 Days Ago Value"
   - "Current Value"
   - "5-Day Performance"
8. Look for expandable section: "📋 Daily Performance Table"
9. Click to expand "📋 Daily Performance Table" (if collapsed)
10. Review the history table
11. Scroll to view the line chart: "Portfolio Value Trend - 'If You Invested 5 Days Ago'"

**Expected Results**:
- Message appears: "✅ Loaded X day(s) of historical data!" (X = 2-4 days)
- Under "Key Metrics", three metrics displayed:
  - **5 Days Ago Value**: A dollar amount (e.g., $11,800.00)
  - **Current Value**: Today's portfolio value
  - **5-Day Performance**: Change amount and percentage (e.g., +$200.00, +1.69%)
- History table shows multiple rows (3-5 rows):
  - **Date** column: Dates in format YYYY-MM-DD (e.g., 2025-12-04, 2025-12-05)
  - **Portfolio Value** column: Different dollar amounts for each day
  - **Daily Change** column: Shows $+X.XX or $-X.XX (first row shows "-")
  - **Change %** column: Shows percentage change (first row shows "-")
- Line chart displays:
  - A line graph with data points (markers) for each day
  - X-axis labeled "Date" showing dates
  - Y-axis labeled "Value (USD)" showing dollar amounts
  - A dashed gray horizontal reference line labeled "Initial Investment: $12,000.00"
  - Line color: green (if profitable) or red (if loss)
  - Percentage annotations on data points (if change > 0.01%)
- Each day has a different portfolio value (not all the same)

**Pass Criteria**: 
- History automatically loads when portfolio is created
- Shows at least 3-5 days of history
- Each day has a different portfolio value
- Chart displays correctly with proper scaling
- Reference line for initial investment is visible
- Table shows daily changes and percentages

**Verification**:
- [ ] History loads automatically after portfolio creation
- [ ] Count rows in history table (should be 3-5 rows)
- [ ] Verify dates are different (not all the same day)
- [ ] Verify portfolio values vary between days
- [ ] Check that chart shows a line (not flat if values differ)
- [ ] Verify reference line is visible at $12,000
- [ ] Confirm daily change and percentage columns populated

---

## Test Case 8: Strategy Selection Validation (0, 1, 2, 3+ Strategies)

**Objective**: Verify that strategy selection validation works for all scenarios (0, 1, 2, and 3+ strategies).

**Pre-Conditions**: Application is running. Refresh page or click "Create New Portfolio" to start fresh.

**Detailed Steps**:

**Test A - No strategies selected:**
1. Enter a valid investment amount: `6000.00` (six thousand dollars)
2. Verify green "Valid investment amount" message
3. In "Select Investment Strategies" section, ensure **NO** checkboxes are checked
4. Observe the message below the checkboxes
5. Look at the "Create Portfolio" button state
6. Try clicking the "Create Portfolio" button (if enabled)

**Test B - One strategy selected:**
7. Check **ONLY** "Ethical Investing" checkbox
8. Observe button state
9. Verify no error messages appear

**Test C - Two strategies selected:**
10. Check "Ethical Investing" AND "Index Investing" (both checked)
11. Observe button state
12. Verify no error messages appear

**Test D - Three strategies selected:**
13. Check "Ethical Investing", "Index Investing", AND "Quality Investing" (all three checked)
14. Observe the message that appears
15. Check button state
16. Try clicking the "Create Portfolio" button (if enabled)

**Expected Results**:

**Test A (0 strategies)**:
- Yellow warning message: "Please select at least one investment strategy"
- "Create Portfolio" button is **disabled** (grayed out, not clickable)

**Test B (1 strategy)**:
- No warning or error message appears
- "Create Portfolio" button is **enabled** (red color, clickable)

**Test C (2 strategies)**:
- No warning or error message appears
- "Create Portfolio" button is **enabled** (red color, clickable)

**Test D (3+ strategies)**:
- Red error message: "Please select maximum 2 investment strategies"
- "Create Portfolio" button is **disabled** (grayed out, not clickable)

**Pass Criteria**: 
- System correctly validates 0, 1, 2, and 3+ strategy selections
- Appropriate messages displayed for each case
- Button state matches validation (enabled only for 1-2 strategies)
- Button cannot be clicked when validation fails

**Verification**:
- [ ] 0 strategies: Warning message appears, button disabled
- [ ] 1 strategy: No error, button enabled
- [ ] 2 strategies: No error, button enabled
- [ ] 3+ strategies: Error message appears, button disabled
- [ ] Button clickable only when 1-2 strategies selected

---

## Test Case 9: Portfolio Breakdown - Stock Information and Calculations

**Objective**: Verify that all stock information is displayed correctly and calculations are accurate.

**Pre-Conditions**: Application is running. Create a portfolio for this test.

**Detailed Steps**:
1. Create a portfolio:
   - Enter investment amount: `7500.00` (seven thousand five hundred dollars)
   - Select "Ethical Investing" strategy
   - Click "Create Portfolio"
   - Wait for portfolio to load
2. Scroll to "Portfolio Breakdown" section
3. Review the stock holdings table
4. For EACH stock in the table, verify:
   - Stock ticker symbol (should be AAPL, ADBE, or NSRGY)
   - Description (should mention the strategy, e.g., "ESG practices" for AAPL)
   - Allocated Amount (should be approximately $2,500.00 each)
   - Current Price (should be a real price > $0)
   - Shares (should be a whole number, no decimals)
   - Current Value (should equal: Shares × Current Price)
5. Manually verify calculations:
   - Pick one stock (e.g., AAPL)
   - Note its "Shares" value (e.g., 12)
   - Note its "Current Price" value (e.g., $175.50)
   - Calculate: Shares × Current Price (e.g., 12 × $175.50 = $2,106.00)
   - Compare with "Current Value" shown in table (should match)
6. Sum all "Allocated Amount" values
7. Compare sum with investment amount ($7,500.00)
8. Sum all "Current Value" values
9. Compare sum with "Current Portfolio Value" shown in Portfolio Summary

**Expected Results**:
- Table has exactly **3 rows** (one for each stock)
- Each row has **6 columns**: Stock, Description, Allocated Amount, Current Price, Shares, Current Value
- Descriptions are meaningful and strategy-specific:
  - AAPL: Mentions "ESG practices", "sustainability", or "ethical"
  - ADBE: Mentions "sustainability" or "ethical"
  - NSRGY: Mentions "ethical sourcing" or similar
- All prices are greater than $0.00
- All shares are whole numbers (integers, no decimals)
- For each stock: **Current Value = Shares × Current Price** (exactly matches)
- Sum of Allocated Amounts = $7,500.00 (may have $0.01 rounding difference)
- Sum of Current Values = Current Portfolio Value (shown in summary, matches exactly)

**Pass Criteria**: 
- All stock information is accurate
- Calculations are correct (Current Value = Shares × Price)
- Descriptions match the strategy
- No $0.00 prices (unless stock is actually delisted)
- Sums match expected values

**Verification**:
- [ ] Table has exactly 3 rows
- [ ] All 6 columns present for each row
- [ ] Pick one stock, manually calculate: Shares × Price = Current Value (matches)
- [ ] Sum all allocated amounts (equals $7,500.00, ±$0.01)
- [ ] Sum all current values (equals Portfolio Value in summary)
- [ ] All prices > $0.00
- [ ] All shares are whole numbers
- [ ] Descriptions mention strategy keywords

---

## Test Case 10: Portfolio History Chart and Performance Evaluation

**Objective**: Test the portfolio history visualization and performance evaluation messages.

**Pre-Conditions**: Application is running. Create a portfolio for this test.

**Detailed Steps**:
1. Create a portfolio:
   - Enter investment amount: `11000.00` (eleven thousand dollars)
   - Select "Quality Investing" strategy
   - Click "Create Portfolio"
   - Wait for portfolio and history to load
2. Scroll to "📈 Portfolio Performance History" section
3. Review the line chart: "Portfolio Value Trend - 'If You Invested 5 Days Ago'"
4. Check the chart features:
   - Line color (should be green if profitable, red if loss)
   - Data points with markers (circles on the line)
   - Reference line for initial investment (dashed gray horizontal line)
   - Percentage annotations on points (if change > 0.01%)
   - Axis labels
5. Scroll below the chart to "📊 Performance Summary"
6. Review the two metrics displayed side-by-side:
   - Left box: "5-Day Change"
   - Right box: "vs Initial Investment"
7. Scroll further down to "Investment Evaluation" message
8. Review the evaluation message

**Expected Results**:

**Chart displays:**
- A line graph with 3-5 data points (one for each day)
- X-axis labeled "Date" showing dates
- Y-axis labeled "Value (USD)" showing dollar amounts
- Line is colored: green (for gain) or red (for loss)
- Dashed gray horizontal line labeled "Initial Investment: $11,000.00"
- Markers (circles) on each data point
- Percentage labels on points (e.g., "-10.35%", "+0.44%")
- Chart is interactive (can hover to see values, zoom, pan)

**Performance Summary shows:**
- Two boxes side-by-side
- Left box: "5-Day Change" with:
  - Dollar amount (e.g., +$20.62)
  - Percentage (e.g., +0.44%)
  - Green background if positive, red if negative
- Right box: "vs Initial Investment" with:
  - Dollar amount (e.g., -$517.39)
  - Percentage (e.g., -9.95%)
  - Green background if positive, red if negative

**Investment Evaluation shows:**
- Either a green success box (if profitable) or yellow warning box (if loss)
- Message explains: "This portfolio would have been profitable/loss if created 5 days ago"
- Shows 5-day trend: "Value changed from **$X,XXX.XX** to **$Y,YYY.YY** (Z%)"
- Shows vs initial: "Current value is **$X,XXX.XX** compared to **$Y,YYY.YY** invested (Z%)"
- Numbers have proper spacing (e.g., "$4,661.99 to $4,682.61" not "$4,661.99to$4,682.61")

**Pass Criteria**: 
- Chart displays correctly with all features
- Performance metrics are accurate
- Evaluation message is clear and properly formatted
- Spacing in numbers is correct (no missing spaces)
- Colors match performance (green for gain, red for loss)

**Verification**:
- [ ] Chart displays with line and data points
- [ ] Reference line visible at $11,000
- [ ] Chart shows variation (not flat line if values differ)
- [ ] Performance summary shows two metrics
- [ ] Colors match performance (green/red)
- [ ] Evaluation message displays correctly
- [ ] Numbers have proper spacing (space between number and "to")
- [ ] Percentages match calculations

---

## Additional Notes for Graders

### Testing Environment:
- **Browser**: Use Chrome, Firefox, or Safari (latest versions recommended)
- **Internet**: REQUIRED - Application fetches real-time stock prices from internet
- **Time**: Each test case takes 1-3 minutes (allow extra time for API calls)
- **Data**: Stock prices are real-time and will vary during testing

### Common Issues and Solutions:

**Issue: Prices showing $0.00**
- **Solution**: Wait a few seconds and refresh the page, or check internet connection
- **Note**: Some stocks may have delayed data, wait 10-15 seconds

**Issue: History not loading**
- **Solution**: This is normal on first creation - history loads automatically. Wait 10-15 seconds after portfolio creation.

**Issue: Chart shows flat line**
- **Solution**: This is normal if stock prices haven't changed much. Check that dates in the table are different.

**Issue: Slow loading**
- **Solution**: API calls may take 5-10 seconds - be patient. This is expected behavior.

**Issue: "Use Suggested Amount" button doesn't update field**
- **Solution**: Click the button and wait for page refresh (1-2 seconds). The amount should update automatically.

**Issue: Portfolio not creating**
- **Solution**: 
  - Check that investment amount is ≥ $5,000
  - Verify 1-2 strategies are selected
  - Check internet connection for price fetching
  - Wait for API calls to complete

### Expected Behavior:
- Portfolio history automatically backfills when portfolio is created
- Prices update when "Refresh Portfolio Value" is clicked
- Leftover cash is normal (due to whole share purchases - can't buy fractional shares)
- Small variations in portfolio values are expected (market fluctuations)
- Investment optimizer suggests amounts to minimize leftover cash
- "Use Suggested Amount" button updates the input field immediately

### Success Criteria:
- All 10 test cases should pass
- Application should be stable (no crashes)
- All features should be accessible and functional
- Data should be accurate and calculations correct
- Visualizations should display correctly
- All buttons and interactions should work as expected

### Test Case Summary:

| Test Case | Feature Tested | Expected Duration | Critical? |
|-----------|---------------|-------------------|-----------|
| 1 | Investment Validation | 1 minute | Yes |
| 2 | Single Strategy Creation | 2 minutes | Yes |
| 3 | Dual Strategy Creation | 2 minutes | Yes |
| 4 | Investment Optimizer | 2 minutes | Yes (Extra Feature) |
| 5 | Use Suggested Amount | 2 minutes | Yes |
| 6 | Portfolio Refresh | 2 minutes | Yes |
| 7 | 5-Day History | 2 minutes | Yes |
| 8 | Strategy Validation | 2 minutes | Yes |
| 9 | Stock Information | 2 minutes | Yes |
| 10 | History Chart & Evaluation | 2 minutes | Yes |

**Total Estimated Testing Time**: ~20-25 minutes

---

## Troubleshooting

If a test case fails:
1. Note the specific step where it failed
2. Note the expected vs actual result
3. Check browser console for errors (Press F12 → Console tab)
4. Verify internet connection is working
5. Try refreshing the page and retrying
6. Check that all dependencies are installed correctly (`pip3 install -r requirements.txt`)
7. Verify Python version is 3.8 or higher (`python3 --version`)

---

**End of Test Cases**

