"""
Investment Strategy Mapper
Maps investment strategies to their corresponding stocks/ETFs
"""

STRATEGY_MAPPINGS = {
    "Ethical Investing": {
        "stocks": ["AAPL", "ADBE", "NSRGY"],
        "descriptions": {
            "AAPL": "Apple Inc. - Technology company with strong ESG practices",
            "ADBE": "Adobe Inc. - Software company committed to sustainability",
            "NSRGY": "Nestle S.A. - Consumer goods with ethical sourcing"
        }
    },
    "Growth Investing": {
        "stocks": ["MSFT", "GOOGL", "AMZN"],
        "descriptions": {
            "MSFT": "Microsoft Corporation - Technology growth stock",
            "GOOGL": "Alphabet Inc. - Technology and innovation leader",
            "AMZN": "Amazon.com Inc. - E-commerce and cloud computing"
        }
    },
    "Index Investing": {
        "stocks": ["VTI", "IXUS", "ILTB"],
        "descriptions": {
            "VTI": "Vanguard Total Stock Market ETF - Broad market exposure",
            "IXUS": "iShares Core MSCI Total Intl Stk - International diversification",
            "ILTB": "iShares Core 10+ Year USD Bond - Fixed income stability"
        }
    },
    "Quality Investing": {
        "stocks": ["JNJ", "PG", "KO"],
        "descriptions": {
            "JNJ": "Johnson & Johnson - Healthcare quality stock",
            "PG": "Procter & Gamble - Consumer staples leader",
            "KO": "The Coca-Cola Company - Dividend quality stock"
        }
    },
    "Value Investing": {
        "stocks": ["BRK.B", "JPM", "WMT"],
        "descriptions": {
            "BRK.B": "Berkshire Hathaway Inc. - Value investment holding company",
            "JPM": "JPMorgan Chase & Co. - Financial services value stock",
            "WMT": "Walmart Inc. - Retail value stock"
        }
    }
}


def get_stocks_for_strategies(strategies):
    """
    Get all stocks for selected investment strategies
    
    Args:
        strategies: List of strategy names
        
    Returns:
        Dictionary with stocks and their descriptions
    """
    all_stocks = {}
    
    for strategy in strategies:
        if strategy in STRATEGY_MAPPINGS:
            stocks = STRATEGY_MAPPINGS[strategy]["stocks"]
            descriptions = STRATEGY_MAPPINGS[strategy]["descriptions"]
            
            for stock in stocks:
                if stock not in all_stocks:
                    all_stocks[stock] = {
                        "description": descriptions[stock],
                        "strategies": [strategy]
                    }
                else:
                    all_stocks[stock]["strategies"].append(strategy)
    
    return all_stocks


def get_all_strategies():
    """Return list of all available investment strategies"""
    return list(STRATEGY_MAPPINGS.keys())

