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
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enhanced UI
st.markdown("""
    <style>
    /* Global typography */
    body {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }

    /* App background (light theme with stock image) */
    .stApp {
        background-image: linear-gradient(
            to bottom right,
            rgba(102, 126, 234, 0.15),
            rgba(118, 75, 162, 0.15)
        ), url('https://images.unsplash.com/photo-1518544887688-4e3f7bdff1ab?auto=format&fit=crop&w=1600&q=80');
        background-size: cover;
        background-attachment: fixed;
        background-position: center;
    }

    /* Main area */
    .main {
        padding: 2rem 1rem;
        background-color: rgba(255, 255, 255, 0.92);
        border-radius: 12px;
        margin: 1.5rem;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.06);
    }
    
    /* Header styling */
    h1 {
        color: #1f77b4;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    h2 {
        color: #2c3e50;
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 3px solid #3498db;
        padding-bottom: 0.5rem;
    }
    
    h3 {
        color: #34495e;
        font-weight: 600;
        margin-top: 1.5rem;
    }
    
    /* Sidebar padding (class name may change between Streamlit versions) */
    .css-1d391kg, .css-1lcbmhc {
        padding-top: 2rem !important;
    }
    
    /* Sidebar background */
    section[data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.9) !important;
        backdrop-filter: blur(6px);
        border-right: 1px solid rgba(0, 0, 0, 0.05);
    }
    
    /* Button styling */
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* Info boxes */
    .stInfo {
        background-color: #e8f4f8;
        border-left: 4px solid #3498db;
        border-radius: 5px;
        padding: 1rem;
    }
    
    .stSuccess {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        border-radius: 5px;
        padding: 1rem;
    }
    
    .stWarning {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        border-radius: 5px;
        padding: 1rem;
    }
    
    .stError {
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
        border-radius: 5px;
        padding: 1rem;
    }
    
    /* Dataframe styling */
    .dataframe {
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Strategy cards */
    .strategy-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        transition: transform 0.2s;
    }
    
    .strategy-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* Metric cards */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #1f77b4;
    }
    
    [data-testid="stMetricDelta"] {
        font-size: 1rem;
        font-weight: 600;
    }
    
    /* Sidebar input styling */
    .stNumberInput>div>div>input {
        border-radius: 8px;
        border: 2px solid #e0e0e0;
        padding: 0.5rem;
    }
    
    .stNumberInput>div>div>input:focus {
        border-color: #3498db;
        box-shadow: 0 0 0 3px rgba(52, 152, 219, 0.1);
    }
    
    /* Checkbox styling */
    .stCheckbox {
        margin: 0.5rem 0;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        font-weight: 600;
        color: #2c3e50;
    }
    
    /* Chart container */
    .js-plotly-plot {
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(to right, transparent, #3498db, transparent);
        margin: 2rem 0;
    }
    
    /* Welcome message styling */
    .welcome-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    /* Portfolio summary cards */
    .portfolio-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border-left: 4px solid #3498db;
    }
    </style>
    """, unsafe_allow_html=True)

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

# Simple title and subtitle (no emojis)
st.title("Stock Portfolio Suggestion Engine")
st.caption("Create and track your investment portfolio with real-time data")

# Sidebar for user inputs (simpler, no gradient card)
with st.sidebar:
    st.header("Investment Parameters")
    
    # Investment amount input (persist value in session state)
    default_amount = st.session_state.get('investment_input', 5000.0)
    investment_amount = st.number_input(
        "Investment Amount (USD)",
        min_value=0.0,
        value=default_amount,
        step=100.0,
        format="%.2f",
        key="investment_input"
    )
    
    # Validate minimum investment
    is_valid, message = portfolio_engine.validate_investment_amount(investment_amount)
    if not is_valid:
        st.error(message)
    else:
        st.success(message)
    
    # Strategy selection with enhanced styling
    st.markdown("---")
    st.markdown("### Select Investment Strategies")
    st.markdown("<p style='color: #7f8c8d; font-size: 0.9rem; margin-bottom: 1rem;'>Choose 1 or 2 strategies</p>", 
                unsafe_allow_html=True)
    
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
        if st.button("Get Optimal Investment Suggestion", help="Suggests an amount that minimizes leftover cash"):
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
                
                st.markdown("""
                    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 1.5rem; border-radius: 10px; color: white; margin: 1rem 0;'>
                        <h4 style='color: white; margin: 0 0 1rem 0;'>Investment Optimizer Suggestion</h4>
                    </div>
                """, unsafe_allow_html=True)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Suggested Amount", f"${suggestion['suggested_amount']:,.2f}")
                    st.metric("Leftover Cash", f"${suggestion['leftover_cash']:,.2f}")
                with col2:
                    st.metric("Investment Efficiency", f"{suggestion['efficiency']:.1f}%")
                    st.metric("Actual Invested", f"${suggestion['actual_invested']:,.2f}")
                
                if suggestion['leftover_cash'] < suggestion['original_leftover']:
                    improvement = suggestion['original_leftover'] - suggestion['leftover_cash']
                    st.success(f"This suggestion reduces leftover cash by ${improvement:,.2f}")
    
    # Create portfolio button with enhanced styling
    st.markdown("<br>", unsafe_allow_html=True)
    create_portfolio = st.button(
        "Create Portfolio",
        type="primary",
        disabled=not is_valid or len(selected_strategies) == 0 or len(selected_strategies) > 2,
        use_container_width=True
    )

# Main content area
if create_portfolio and is_valid and 1 <= len(selected_strategies) <= 2:
    with st.spinner("Creating portfolio and fetching stock data..."):
        # Use the current value from the input (already updated if user clicked \"Use Suggested Amount\")
        investment_amount = st.session_state.get("investment_input", investment_amount)
        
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
                st.success(f"Loaded {backfilled} day(s) of historical data!")
        
        st.success("Portfolio created successfully!")
        st.rerun()

# Display portfolio if created
if st.session_state.portfolio_created and st.session_state.portfolio_data:
    portfolio_data = st.session_state.portfolio_data
    
    # Prevent duplicate rendering
    if 'portfolio_rendered' not in st.session_state:
        st.session_state.portfolio_rendered = True
    
    # Simple section header for portfolio
    st.subheader("Your Portfolio")
    
    # Portfolio summary in a container
    with st.container():
        # Calculate leftover cash and actual invested
        total_allocated = sum(portfolio_data['allocation'].values())
        leftover_cash = portfolio_data['investment_amount'] - portfolio_data['current_value']
        actual_invested = portfolio_data['current_value']
        investment_efficiency = (actual_invested / portfolio_data['investment_amount'] * 100) if portfolio_data['investment_amount'] > 0 else 0
        
        st.markdown("### 💰 Portfolio Summary")
        
        # Simple, clean summary metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                label="Investment Amount",
                value=f"${portfolio_data['investment_amount']:,.2f}"
            )
        with col2:
            st.metric(
                label="Actual Invested",
                value=f"${actual_invested:,.2f}",
                delta=f"{investment_efficiency:.1f}% efficiency"
            )
        with col3:
            st.metric(
                label="Leftover Cash",
                value=f"${leftover_cash:,.2f}",
                delta=f"{(leftover_cash/portfolio_data['investment_amount']*100):.1f}%"
            )
        
        # Show info about leftover cash
        if leftover_cash > 10:  # Only show if significant leftover
            st.info(f"Note: ${leftover_cash:,.2f} is leftover cash (not invested) because we only buy whole shares. This is normal and expected.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Selected strategies with enhanced cards
    with st.container():
        st.markdown("### Investment Strategies")
        strategy_cols = st.columns(len(portfolio_data['strategies']))
        colors = [
            "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
            "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
            "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)",
            "linear-gradient(135deg, #fa709a 0%, #fee140 100%)"
        ]
        for idx, strategy in enumerate(portfolio_data['strategies']):
            with strategy_cols[idx]:
                color = colors[idx % len(colors)]
                st.markdown(f"""
                    <div style='background: {color}; padding: 1.2rem; border-radius: 10px; 
                                text-align: center; color: white; box-shadow: 0 2px 8px rgba(0,0,0,0.15);
                                transition: transform 0.2s;'>
                        <p style='margin: 0; font-size: 1.1rem; font-weight: 600;'>{strategy}</p>
                    </div>
                """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Portfolio breakdown section
    st.markdown("### Portfolio Breakdown")
    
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
        # Pie chart for allocation with enhanced styling
        allocation_values = [portfolio_data['allocation'][stock] for stock in portfolio_data['stocks']]
        fig_pie = px.pie(
            values=allocation_values,
            names=portfolio_data['stocks'],
            title="Fund Allocation by Stock",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(
            textposition='inside', 
            textinfo='percent+label',
            marker=dict(line=dict(color='#FFFFFF', width=2))
        )
        fig_pie.update_layout(
            font=dict(size=12),
            title_font=dict(size=16, color='#2c3e50'),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Bar chart for current values with enhanced styling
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
        fig_bar.update_traces(
            marker=dict(line=dict(color='#FFFFFF', width=1.5)),
            texttemplate='$%{y:,.0f}',
            textposition='outside'
        )
        fig_bar.update_layout(
            showlegend=False,
            font=dict(size=12),
            title_font=dict(size=16, color='#2c3e50'),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=400,
            yaxis=dict(tickformat='$,.0f')
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Portfolio history - Shows "if you invested 5 days ago" performance
    st.markdown("## Portfolio Performance History")
    
    with st.container():
        st.markdown("### 5-Day Performance Analysis")
        st.info("What this shows: If you had created this portfolio 5 days ago with the same stocks and shares, here's how it would have performed each day. This helps evaluate whether the investment suggestion is worthwhile.")
    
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
        with st.expander("Daily Performance Table", expanded=False):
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
                tickformat='$,.2f',
                gridcolor='rgba(0,0,0,0.1)',
                showgrid=True
            ),
            height=500,
            font=dict(size=12),
            title_font=dict(size=18, color='#2c3e50'),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(
                gridcolor='rgba(0,0,0,0.1)',
                showgrid=True
            )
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
            
        st.markdown("#### Performance Summary")
        col1, col2 = st.columns(2)
        with col1:
            if total_change >= 0:
                st.success(f"5-Day Change:\n\n+${total_change:,.2f}\n({total_change_pct:+.2f}%)")
            else:
                st.error(f"5-Day Change:\n\n${total_change:,.2f}\n({total_change_pct:.2f}%)")
        
        with col2:
            if from_initial >= 0:
                st.success(f"vs Initial Investment:\n\n+${from_initial:,.2f}\n({from_initial_pct:+.2f}%)")
            else:
                st.error(f"vs Initial Investment:\n\n${from_initial:,.2f}\n({from_initial_pct:.2f}%)")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Performance evaluation in a cleaner format
        if len(history_df) >= 5:
            if newest_value > portfolio_data['investment_amount']:
                old_val_str = f"${oldest_value:,.2f}"
                new_val_str = f"${newest_value:,.2f}"
                st.success(f"Investment Evaluation: This portfolio would have been profitable over the last 5 days. The value increased from {old_val_str} to {new_val_str} ({total_change_pct:+.2f}%).")
            else:
                old_val_str = f"${oldest_value:,.2f}"
                new_val_str = f"${newest_value:,.2f}"
                st.warning(f"⚠️ **Investment Evaluation:** This portfolio would have shown a **loss** over the last 5 days. The value decreased from {old_val_str} to {new_val_str} ({total_change_pct:.2f}%).")
        else:
            st.info(f"Tracking: Currently showing {len(history_df)} day(s) of history. Full 5-day performance will be available once complete.")
    else:
        st.info("History Loading: Calculating historical portfolio values for the last 5 days...")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Action buttons
    col1, col2 = st.columns(2)
    with col1:
        # Refresh button
        if st.button("Refresh Portfolio Value", use_container_width=True):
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
                
                # Note about market hours (US market: 9:30 AM - 4:00 PM EST = 6:30 AM - 1:00 PM PST)
                st.info("Note: If prices don't seem to be updating, the market may be closed. US stock market hours are 6:30 AM - 1:00 PM PST (9:30 AM - 4:00 PM EST). During closed hours, prices reflect the last trading day's closing price.")
                
                st.rerun()
    
    with col2:
        # Reset button
        if st.button("Create New Portfolio", use_container_width=True):
            st.session_state.portfolio_created = False
            st.session_state.portfolio_id = None
            st.session_state.portfolio_data = None
            st.rerun()

else:
    # Simple welcome message
    st.info("Use the sidebar to configure your investment portfolio. Select your investment amount and 1–2 strategies to get started.")
    
    st.subheader("Available Investment Strategies")
    
    all_strategies = get_all_strategies()
    for strategy in all_strategies:
        with st.expander(f"{strategy}"):
            stocks = STRATEGY_MAPPINGS[strategy]["stocks"]
            st.write("**Stocks/ETFs in this strategy:**")
            for stock in stocks:
                description = STRATEGY_MAPPINGS[strategy]["descriptions"][stock]
                st.write(f"- **{stock}**: {description}")

