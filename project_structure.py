# project_structure.py
"""
Project Structure:
quant_portfolio_system/
├── core/
│   ├── __init__.py
│   ├── base_strategy.py
│   ├── portfolio_manager.py
│   ├── risk_manager.py
│   └── event_bus.py
├── data/
│   ├── __init__.py
│   ├── data_handler.py
│   ├── market_data.py
│   └── historical_data.py
├── brokers/
│   ├── __init__.py
│   ├── base_broker.py
│   ├── binance_client.py
│   ├── ibkr_client.py
│   └── zerodha_client.py
├── alphas/
│   ├── __init__.py
│   ├── alpha_base.py
│   └── alpha1_pairs.py
├── backtesting/
│   ├── __init__.py
│   ├── backtest_engine.py
│   └── walk_forward.py
├── config/
│   ├── __init__.py
│   └── settings.py
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   └── performance.py
└── main.py
"""