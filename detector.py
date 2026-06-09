from data import load_data

# find the higher high that BOS (break of Structure)
# "The current candle's high is higher than the n candles before it AND higher than the n candles after it"

# store the swing highs and lows in this list


def find_swings(df):
    swing_highs = []
    swing_lows = []
    for i in range(3, len(df) - 3):
        current_high = df['high'].iloc[i]
        current_low = df['low'].iloc[i]

    #  i.e index-1(1st candle), index-2 (2nd candle), index-3 (3rd candle) all to the left
        left_check_high = current_high > df['high'].iloc[i -
                                                         1] and current_high > df['high'].iloc[i-2] and current_high > df['high'].iloc[i-3]
        right_check_high = current_high > df['high'].iloc[i +
                                                          1] and current_high > df['high'].iloc[i+2] and current_high > df['high'].iloc[i+3]

        left_check_low = current_low < df['low'].iloc[i -
                                                      1] and current_low < df['low'].iloc[i-2] and current_low < df['low'].iloc[i-3]
        right_check_low = current_low < df['low'].iloc[i +
                                                       1] and current_low < df['low'].iloc[i+2] and current_low < df['low'].iloc[i+3]

    #  current high has to beat the 3 candles on the left and three on the right
        if left_check_high and right_check_high:
            swing_highs.append(
                {"index": i, "price": current_high, "time": df['timestamp'].iloc[i]})

    #  current low  has to beat the 3 candles on the left and three on the right
        if left_check_low and right_check_low:
            swing_lows.append(
                {"index": i, "price": current_low, "time": df['timestamp'].iloc[i]})
    return swing_highs, swing_lows


# ALGO EXPLAINED

# first loop over the each swing high
# and then loop from the each swing high and and in the length of the dataframe
# then compare for bullish break of structure, where the closing price is greater than the current swing high price we are checking against
# for the bearish side we want to check if the close is less then the current swing low, to verify a change in structure
# Then further more we walk back, by looping from where we got the break of structure, back to zero to find the order block
# for a bullish market a valid order block closing price should be less then the next opening candle price
# for a bearish market  the closing price of the previous candle should be higher than the opening price of the next candle
# then we append the dict into the order blocks list(obs)

def find_order_block(df, swing_highs, swing_lows):
    obs = []

    for swing_high in swing_highs:
        for j in range(swing_high['index'] + 3, len(df)):
            if df['close'].iloc[j] > swing_high['price']:
                for k in range(j, 0, -1):
                    if df['close'].iloc[k] < df['open'].iloc[k]:
                        obs.append({
                            "type": "bullish",
                            "index": k,
                            "open": df['open'].iloc[k],
                            "close": df['close'].iloc[k],
                            "time": df['timestamp'].iloc[k],
                            "bos_index": j
                        })
                        break
                break

    for swing_low in swing_lows:
        for j in range(swing_low['index'] + 3, len(df)):
            if df['close'].iloc[j] < swing_low['price']:
                for k in range(j, 0, -1):
                    if df['close'].iloc[k] > df['open'].iloc[k]:
                        obs.append({
                            "type": "bearish",
                            "index": k,
                            "open": df['open'].iloc[k],
                            "close": df['close'].iloc[k],
                            "time": df['timestamp'].iloc[k],
                            "bos_index": j
                        })
                        break
                break

    return obs
