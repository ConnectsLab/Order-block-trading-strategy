from data import load_data
from detector import find_swings, find_order_block

df = load_data("BTC/USDT", 1000, "1h")
swing_highs, swing_lows = find_swings(df)
obs = find_order_block(df, swing_highs, swing_lows)


results = []

for ob in obs:
    for i in range(ob['bos_index'], len(df)):
        if ob['type'] == 'bullish' and df['low'].iloc[i] <= ob['open']:
            entry = ob['open']
            sl = ob['close']
            tp = entry + 2 * (entry - sl)
            for t in range(i, len(df)):
                if df['low'].iloc[t] <= sl:
                    results.append({
                        "type": ob['type'],
                        "entry": entry,
                        "sl": sl,
                        "tp": tp,
                        "outcome": "loss",
                        "time": df['timestamp'].iloc[t]
                    })
                    break
                if df['high'].iloc[t] >= tp:
                    results.append({
                        "type": ob['type'],
                        "entry": entry,
                        "sl": sl,
                        "tp": tp,
                        "outcome": "win",
                        "time": df['timestamp'].iloc[t]
                    })
                    break
            break
        elif ob['type'] == 'bearish' and df['high'].iloc[i] >= ob['open']:
            entry = ob['open']
            sl = ob['close']
            tp = entry - 2 * (sl - entry)
            for t in range(i, len(df)):
                if df['high'].iloc[t] >= sl:
                    results.append({
                        "type": ob['type'],
                        "entry": entry,
                        "sl": sl,
                        "tp": tp,
                        "outcome": "loss",
                        "time": df['timestamp'].iloc[t]
                    })
                    break
                if df['low'].iloc[t] <= tp:
                    results.append({
                        "type": ob['type'],
                        "entry": entry,
                        "sl": sl,
                        "tp": tp,
                        "outcome": "win",
                        "time": df['timestamp'].iloc[t]
                    })
                    break
            break

wins = [r for r in results if r['outcome'] == 'win']
losses = [r for r in results if r['outcome'] == 'loss']

print(f"Total trades: {len(results)}")
print(f"Wins: {len(wins)}")
print(f"Losses: {len(losses)}")
print(f"Win rate: {len(wins) / len(results) * 100:.1f}%")
