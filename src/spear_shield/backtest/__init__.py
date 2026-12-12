# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""历史回测：数据契约、执行引擎及基准研究。"""

from .engine import BacktestEngine
from .models import (
    BacktestConfig,
    BacktestResult,
    CorporateAction,
    MarketData,
    ProtectiveStop,
    Target,
    TradingCalendar,
)

__all__ = [
    "BacktestEngine",
    "BacktestConfig",
    "BacktestResult",
    "CorporateAction",
    "MarketData",
    "ProtectiveStop",
    "Target",
    "TradingCalendar",
]
