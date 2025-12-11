"""
Stock Portfolio Suggestion Engine - Main Application
Streamlit-based web interface
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from strategy_mapper import get_stocks_for_strategies, get_all_strategies, STRATEGY_MAPPINGS
from portfolio_engine import PortfolioEngine
from data_manager import DataManager

# Page configuration
st.set_page_config(
    page_title="Stock Portfolio Suggestion Engine",
    page_icon="📈",
    layout="wide"
)

# Initialize session state
if 'portfolio_created' not in st.session_state:
    st.session_state.portfolio_created = False
if 'portfolio_id' not in st.session_state:
    st.session_state.portfolio_id = None
if 'portfolio_data' not in st.session_state:
    st.session_state.portfolio_data = None

# Initialize components
portfolio_engine = PortfolioEngine()
data_manager = DataManager()

# Title and header
st.title("📈 Stock Portfolio Suggestion Engine")
st.markdown("---")

# Sidebar for user inputs
with st.sidebar:
    st.header("Investment Parameters")
    
    # Investment amount input (use suggested if available)
    default_amount = st.session_state.get('suggested_amount', 5000.0) if 'suggested_amount' in st.session_state else 5000.0
    investment_amount = st.number_input(
        "Investment Amount (USD)",
        min_value=0.0,
        value=default_amount,
        step=100.0,
        format="%.2f",
        key="investment_input"
    )
    
    # Clear suggested amount if user manually changes input
    if 'suggested_amount' in st.session_state and investment_amount != st.session_state.suggested_amount:
        if st.session_state.suggested_amount != 5000.0:  # Don't clear on initial load
            del st.session_state.suggested_amount
    
    # Validate minimum investment
    is_valid, message = portfolio_engine.validate_investment_amount(investment_amount)
    if not is_valid:
        st.error(message)
    else:
        st.success(message)
    
    # Strategy selection
    st.subheader("Select Investment Strategies")
    st.caption("Choose 1 or 2 strategies")
    
    all_strategies = get_all_strategies()
    selected_strategies = []
    
    for strategy in all_strategies:
        if st.checkbox(strategy, key=f"strategy_{strategy}"):
            selected_strategies.append(strategy)
    
    if len(selected_strategies) == 0:
        st.warning("Please select at least one investment strategy")
    elif len(selected_strategies) > 2:
        st.error("Please select maximum 2 investment strategies")
    
    # Extra Feature: Investment Amount Optimizer
    if is_valid and 1 <= len(selected_strategies) <= 2:
        if st.button("💡 Get Optimal Investment Suggestion", help="Suggests an amount that minimizes leftover cash"):
            with st.spinner("Calculating optimal investment amount..."):
                stocks_dict = get_stocks_for_strategies(selected_strategies)
                stocks_list = list(stocks_dict.keys())
                
                # Get current prices
                prices = portfolio_engine.get_current_prices(stocks_list)
                
                # Get suggestion
                suggestion = portfolio_engine.suggest_optimal_investment(
                    stocks_list, 
                    investment_amount, 
                    prices
                )
                
                if suggestion["suggested_amount"] != investment_amount:
                    st.info("💡 **Investment Optimizer Suggestion**")
                    st.write(f"**Suggested Amount:** ${suggestion['suggested_amount']:,.2f}")
                    st.write(f"**Leftover Cash:** ${suggestion['leftover_cash']:,.2f}")
                    st.write(f"**Investment Efficiency:** {suggestion['efficiency']:.1f}%")
                    st.write(f"**Actual Invested:** ${suggestion['actual_invested']:,.2f}")
                    
                    if suggestion['leftover_cash'] < suggestion['original_leftover']:
                        st.success(f"✅ This suggestion reduces leftover cash by ${suggestion['original_leftover'] - suggestion['leftover_cash']:,.2f}")
                    
                    if st.button("✅ Use Suggested Amount", key="use_suggested"):
                        st.session_state.suggested_amount = suggestion["suggested_amount"]
                        # Update the number input value directly so it reflects immediately
                        st.session_state["investment_input"] = suggestion["suggested_amount"]
                        st.rerun()
                else:
                    st.success(f"✅ Your current amount (${investment_amount:,.2f}) is already optimal!")
                    st.write(f"**Leftover Cash:** ${suggestion['leftover_cash']:,.2f}")
                    st.write(f"**Investment Efficiency:** {suggestion['efficiency']:.1f}%")
    
    # Create portfolio button
    create_portfolio = st.button(
        "Create Portfolio",
        type="primary",
        disabled=not is_valid or len(selected_strategies) == 0 or len(selected_strategies) > 2
    )

# Main content area
if create_portfolio and is_valid and 1 <= len(selected_strategies) <= 2:
    with st.spinner("Creating portfolio and fetching stock data..."):
        # Get stocks for selected strategies
        stocks_dict = get_stocks_for_strategies(selected_strategies)
        stocks_list = list(stocks_dict.keys())
        
        # Allocate funds
        allocation = portfolio_engine.allocate_funds(stocks_list, investment_amount)
        
        # Get current prices
        prices = portfolio_engine.get_current_prices(stocks_list)
        
        # Calculate shares
        shares = portfolio_engine.calculate_shares(allocation, prices)
        
        # Calculate portfolio value
        portfolio_value = portfolio_engine.calculate_portfolio_value(shares, prices)
        
        # Create portfolio ID (same ID for same strategies/amount, persists across days)
        portfolio_id = data_manager.create_portfolio_id(selected_strategies, investment_amount)
        
        # Save portfolio data
        portfolio_data = {
            "id": portfolio_id,
            "strategies": selected_strategies,
            "investment_amount": investment_amount,
            "stocks": stocks_list,
            "allocation": allocation,
            "shares": shares,
            "prices": prices,
            "current_value": portfolio_value,
            "stocks_info": stocks_dict,
            "created_date": datetime.now().strftime("%Y-%m-%d")
        }
        
        st.session_state.portfolio_data = portfolio_data
        st.session_state.portfolio_id = portfolio_id
        st.session_state.portfolio_created = True
        
        # Initialize portfolio history (adds today's value)
        data_manager.initialize_portfolio_history(portfolio_id, portfolio_value)
        
        # Backfill history for previous days (if available)
        with st.spinner("Loading historical data for previous days..."):
            backfilled = data_manager.backfill_portfolio_history(
                portfolio_id, 
                portfolio_engine, 
                shares,
                days=4  # Backfill 4 previous days to get total of 5 days
            )
            if backfilled > 0:
                st.success(f"✅ Loaded {backfilled} day(s) of historical data!")
        
        st.success("Portfolio created successfully!")
        st.rerun()

# Display portfolio if created
if st.session_state.portfolio_created and st.session_state.portfolio_data:
    portfolio_data = st.session_state.portfolio_data
    
    # Prevent duplicate rendering
    if 'portfolio_rendered' not in st.session_state:
        st.session_state.portfolio_rendered = True
    
    # Main header with better styling
    st.markdown("## 📊 Your Portfolio")
    st.markdown("---")
    
    # Portfolio summary in a container
    with st.container():
        # Calculate leftover cash and actual invested
        total_allocated = sum(portfolio_data['allocation'].values())
        leftover_cash = portfolio_data['investment_amount'] - portfolio_data['current_value']
        actual_invested = portfolio_data['current_value']
        investment_efficiency = (actual_invested / portfolio_data['investment_amount'] * 100) if portfolio_data['investment_amount'] > 0 else 0
        
        st.markdown("### 💰 Portfolio Summary")
        
        # Portfolio summary metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Investment Amount",
                f"${portfolio_data['investment_amount']:,.2f}"
            )
        with col2:
            st.metric(
                "Actual Invested",
                f"${actual_invested:,.2f}",
                f"{investment_efficiency:.1f}% efficiency"
            )
        with col3:
            st.metric(
                "Leftover Cash",
                f"${leftover_cash:,.2f}",
                f"{(leftover_cash/portfolio_data['investment_amount']*100):.1f}%"
            )
        
        # Show info about leftover cash
        if leftover_cash > 10:  # Only show if significant leftover
            st.info(f"💡 **Note:** ${leftover_cash:,.2f} is leftover cash (not invested) because we only buy whole shares. This is normal and expected.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Selected strategies in a cleaner format
    with st.container():
        st.markdown("### 📋 Investment Strategies")
        strategy_cols = st.columns(len(portfolio_data['strategies']))
        for idx, strategy in enumerate(portfolio_data['strategies']):
            with strategy_cols[idx]:
                st.markdown(f"<div style='padding: 10px; background-color: #f0f2f6; border-radius: 5px; text-align: center;'><strong>✅ {strategy}</strong></div>", 
                           unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Portfolio breakdown section
    st.markdown("### 📊 Portfolio Breakdown")
    
    # Create portfolio table
    portfolio_table_data = []
    for stock in portfolio_data['stocks']:
        stock_info = portfolio_data['stocks_info'][stock]
        portfolio_table_data.append({
            "Stock": stock,
            "Description": stock_info['description'],
            "Allocated Amount": f"${portfolio_data['allocation'][stock]:,.2f}",
            "Current Price": f"${portfolio_data['prices'][stock]:,.2f}",
            "Shares": portfolio_data['shares'][stock],
            "Current Value": f"${portfolio_data['shares'][stock] * portfolio_data['prices'][stock]:,.2f}"
        })
    
    # Display table once
    df_portfolio = pd.DataFrame(portfolio_table_data)
    st.dataframe(df_portfolio, use_container_width=True, hide_index=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Allocation Visualization")
    col1, col2 = st.columns(2)
    
    with col1:
        # Pie chart for allocation
        allocation_values = [portfolio_data['allocation'][stock] for stock in portfolio_data['stocks']]
        fig_pie = px.pie(
            values=allocation_values,
            names=portfolio_data['stocks'],
            title="Fund Allocation by Stock",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Bar chart for current values
        current_values = [portfolio_data['shares'][stock] * portfolio_data['prices'][stock] 
                         for stock in portfolio_data['stocks']]
        fig_bar = px.bar(
            x=portfolio_data['stocks'],
            y=current_values,
            title="Current Value by Stock",
            labels={"x": "Stock", "y": "Value (USD)"},
            color=current_values,
            color_continuous_scale='Blues'
        )
        fig_bar.update_layout(showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Portfolio history - Shows "if you invested 5 days ago" performance
    st.markdown("## 📈 Portfolio Performance History")
    
    with st.container():
        st.markdown("### 📊 5-Day Performance Analysis")
        st.info("💡 **What this shows:** If you had created this portfolio 5 days ago with the same stocks and shares, here's how it would have performed each day. This helps evaluate whether the investment suggestion is worthwhile.")
    
    # Calculate current value
    current_value = portfolio_engine.calculate_portfolio_value(
        portfolio_data['shares'],
        portfolio_data['prices']
    )
    
    # Update today's value in history (will update if same day, or add new entry if new day)
    data_manager.add_portfolio_value(st.session_state.portfolio_id, current_value)
    
    # Get history
    history_df = data_manager.get_portfolio_history_df(st.session_state.portfolio_id)
    
    if not history_df.empty:
        # Calculate performance metrics
        if len(history_df) > 1:
            oldest_value = history_df['value'].iloc[0]
            newest_value = history_df['value'].iloc[-1]
            total_change = newest_value - oldest_value
            total_change_pct = (total_change / oldest_value * 100) if oldest_value > 0 else 0
            
            # Display performance summary in a card-like layout
            st.markdown("#### Key Metrics")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric(
                    "5 Days Ago Value",
                    f"${oldest_value:,.2f}"
                )
            with col2:
                st.metric(
                    "Current Value",
                    f"${newest_value:,.2f}"
                )
            with col3:
                # Color code the performance metric
                if total_change >= 0:
                    st.metric(
                        "5-Day Performance",
                        f"${total_change:,.2f}",
                        f"{total_change_pct:+.2f}%"
                    )
                else:
                    st.metric(
                        "5-Day Performance",
                        f"${total_change:,.2f}",
                        f"{total_change_pct:.2f}%"
                    )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # History table in expandable section
        with st.expander("📋 Daily Performance Table", expanded=False):
            # Format the dataframe for display with performance indicators
            display_df = history_df.copy()
            display_df['date'] = display_df['date'].dt.strftime('%Y-%m-%d')
            
            # Add day-over-day change
            display_df['day_change'] = display_df['value'].diff()
            display_df['day_change_pct'] = (display_df['day_change'] / display_df['value'].shift(1) * 100)
            
            # Format for display
            display_table = pd.DataFrame({
                'Date': display_df['date'],
                'Portfolio Value': display_df['value'].apply(lambda x: f"${x:,.2f}"),
                'Daily Change': display_df['day_change'].apply(lambda x: f"${x:+,.2f}" if pd.notna(x) else "-"),
                'Change %': display_df['day_change_pct'].apply(lambda x: f"{x:+.2f}%" if pd.notna(x) else "-")
            })
            
            # Display history table
            st.dataframe(display_table, use_container_width=True, hide_index=True)
        
        # Calculate value range for better visualization
        min_value = history_df['value'].min()
        max_value = history_df['value'].max()
        value_range = max_value - min_value
        initial_investment = portfolio_data['investment_amount']
        
        # Create enhanced chart with better scaling for small changes
        fig_history = px.line(
            history_df,
            x="date",
            y="value",
            title="Portfolio Value Trend - 'If You Invested 5 Days Ago'",
            labels={"date": "Date", "value": "Portfolio Value (USD)"},
            markers=True
        )
        
        # Add reference line for initial investment
        fig_history.add_hline(
            y=initial_investment,
            line_dash="dash",
            line_color="gray",
            annotation_text=f"Initial: ${initial_investment:,.2f}",
            annotation_position="right"
        )
        
        # Color code the line based on gain/loss
        if max_value >= initial_investment:
            line_color = '#2ecc71'  # Green for gain
        else:
            line_color = '#e74c3c'  # Red for loss
        
        fig_history.update_traces(
            line_color=line_color, 
            line_width=4, 
            marker_size=12,
            marker_color=line_color
        )
        
        # Improve y-axis to show small changes better
        # Use a range that's centered around the data but shows variation
        if value_range > 0:
            # Add padding to show variation clearly
            y_padding = max(value_range * 0.2, initial_investment * 0.01)  # At least 1% of investment or 20% of range
            y_min = min(min_value, initial_investment) - y_padding
            y_max = max(max_value, initial_investment) + y_padding
        else:
            # If no variation, show a small range around the value
            y_min = initial_investment * 0.995
            y_max = initial_investment * 1.005
        
        fig_history.update_layout(
            xaxis_title="Date",
            yaxis_title="Value (USD)",
            hovermode='x unified',
            showlegend=False,
            yaxis=dict(
                range=[y_min, y_max],
                tickformat='$,.2f'
            ),
            height=500
        )
        
        # Add annotations for gain/loss at each point
        for idx, row in history_df.iterrows():
            value = row['value']
            date = row['date']
            change = value - initial_investment
            change_pct = (change / initial_investment * 100) if initial_investment > 0 else 0
            
            # Only annotate if there's a meaningful change
            if abs(change_pct) > 0.01:  # More than 0.01%
                fig_history.add_annotation(
                    x=date,
                    y=value,
                    text=f"{change_pct:+.2f}%",
                    showarrow=True,
                    arrowhead=2,
                    arrowcolor=line_color,
                    bgcolor="white",
                    bordercolor=line_color,
                    borderwidth=1,
                    font=dict(size=10, color=line_color)
                )
        
        st.plotly_chart(fig_history, use_container_width=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Add gain/loss summary below chart in a better layout
        if len(history_df) > 0:
            first_value = history_df['value'].iloc[0]
            last_value = history_df['value'].iloc[-1]
            total_change = last_value - first_value
            total_change_pct = (total_change / first_value * 100) if first_value > 0 else 0
            
            # Also show change from initial investment
            from_initial = last_value - initial_investment
            from_initial_pct = (from_initial / initial_investment * 100) if initial_investment > 0 else 0
            
            st.markdown("#### 📊 Performance Summary")
            col1, col2 = st.columns(2)
            with col1:
                if total_change >= 0:
                    st.success(f"**5-Day Change:**\n\n+${total_change:,.2f}\n({total_change_pct:+.2f}%)")
                else:
                    st.error(f"**5-Day Change:**\n\n${total_change:,.2f}\n({total_change_pct:.2f}%)")
            
            with col2:
                if from_initial >= 0:
                    st.success(f"**vs Initial Investment:**\n\n+${from_initial:,.2f}\n({from_initial_pct:+.2f}%)")
                else:
                    st.error(f"**vs Initial Investment:**\n\n${from_initial:,.2f}\n({from_initial_pct:.2f}%)")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Performance evaluation in a cleaner format
        if len(history_df) >= 5:
            if newest_value > portfolio_data['investment_amount']:
                old_val_str = f"${oldest_value:,.2f}"
                new_val_str = f"${newest_value:,.2f}"
                st.success(f"✅ **Investment Evaluation:** This portfolio would have been **profitable** over the last 5 days! The value increased from {old_val_str} to {new_val_str} ({total_change_pct:+.2f}%).")
            else:
                old_val_str = f"${oldest_value:,.2f}"
                new_val_str = f"${newest_value:,.2f}"
                st.warning(f"⚠️ **Investment Evaluation:** This portfolio would have shown a **loss** over the last 5 days. The value decreased from {old_val_str} to {new_val_str} ({total_change_pct:.2f}%).")
        else:
            st.info(f"📊 **Tracking:** Currently showing {len(history_df)} day(s) of history. Full 5-day performance will be available once complete.")
    else:
        st.info("📊 **History Loading:** Calculating historical portfolio values for the last 5 days...")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Action buttons
    col1, col2 = st.columns(2)
    with col1:
        # Refresh button
        if st.button("🔄 Refresh Portfolio Value", use_container_width=True):
            with st.spinner("Refreshing stock prices..."):
                # Get updated prices
                updated_prices = portfolio_engine.get_current_prices(portfolio_data['stocks'])
                
                # Update portfolio value
                updated_value = portfolio_engine.calculate_portfolio_value(
                    portfolio_data['shares'],
                    updated_prices
                )
                
                # Update session state
                st.session_state.portfolio_data['prices'] = updated_prices
                st.session_state.portfolio_data['current_value'] = updated_value
                
                # Update history (adds/updates today's value)
                data_manager.add_portfolio_value(st.session_state.portfolio_id, updated_value)
                
                st.success(f"Portfolio value updated! Current value: ${updated_value:,.2f}")
                st.rerun()
    
    with col2:
        # Reset button
        if st.button("🔄 Create New Portfolio", use_container_width=True):
            st.session_state.portfolio_created = False
            st.session_state.portfolio_id = None
            st.session_state.portfolio_data = None
            st.rerun()

else:
    # Welcome message
    st.info("👈 Use the sidebar to configure your investment portfolio")
    
    # Display strategy information
    st.header("Available Investment Strategies")
    
    all_strategies = get_all_strategies()
    for strategy in all_strategies:
        with st.expander(f"📋 {strategy}"):
            stocks = STRATEGY_MAPPINGS[strategy]["stocks"]
            st.write("**Stocks/ETFs in this strategy:**")
            for stock in stocks:
                description = STRATEGY_MAPPINGS[strategy]["descriptions"][stock]
                st.write(f"- **{stock}**: {description}")

