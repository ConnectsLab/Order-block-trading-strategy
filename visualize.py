from data import load_data
import plotly.graph_objects as go
from detector import find_swings, find_order_block

df = load_data("BTC/USDT", 100, "1h")
swing_highs, swing_lows = find_swings(df)
obs = find_order_block(df, swing_highs, swing_lows)


fig = go.Figure(data=[go.Candlestick(
    x=df['timestamp'],
    open=df['open'],
    high=df['high'],
    low=df['low'],
    close=df['close']
)])

for ob in obs:
    color = "rgba(0, 255, 0, 0.2)" if ob['type'] == "bullish" else "rgba(255, 0, 0, 0.2)"
    border_color = "rgba(0, 200, 0, 1)" if ob['type'] == "bullish" else "rgba(200, 0, 0, 1)"

    fig.add_shape(type="rect",
                  x0=ob['time'],
                  x1=df['timestamp'].iloc[ob['bos_index']],
                  y0=ob['close'],
                  y1=ob['open'],
                  fillcolor=color,
                  line=dict(width=1, color=border_color)
                  )

fig.add_trace(go.Scatter(
    x=[s['time'] for s in swing_highs],
    y=[s['price'] for s in swing_highs],
    mode='markers',
    marker=dict(color='blue', size=8, symbol='triangle-up'),
    name='Swing High'
))

fig.add_trace(go.Scatter(
    x=[s['time'] for s in swing_lows],
    y=[s['price'] for s in swing_lows],
    mode='markers',
    marker=dict(color='orange', size=8, symbol='triangle-down'),
    name='Swing Low'
))

fig.write_html("chart.html")
