"""
Prophet-based energy forecast.
"""
import glob
import os
import pandas as pd
import cmdstanpy

_cmdstan_dirs = sorted(glob.glob(os.path.expanduser("~/.cmdstan/cmdstan-*")))
if _cmdstan_dirs:
    cmdstanpy.set_cmdstan_path(_cmdstan_dirs[-1])

from prophet import Prophet


def forecast(df: pd.DataFrame, periods: int = 14) -> list[dict]:
    prophet_df = df.rename(columns={"timestamp": "ds", "classroom_waste_kwh": "y"})[["ds", "y"]].dropna()
    model = Prophet(yearly_seasonality=False, weekly_seasonality=True, daily_seasonality=False, changepoint_prior_scale=0.05)
    model.fit(prophet_df)
    future = model.make_future_dataframe(periods=periods)
    forecast_ = model.predict(future)
    return forecast_[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(periods).to_dict('records')
