from data import load_data

# find the higher high that BOS (break of Structure)
# "The current candle's high is higher than the n candles before it AND higher than the n candles after it"

df = load_data("BTC/USDT", 100, "1h")

# store the swing highs and lows in this list

swing_highs = []
swing_lows = []
# Start the loop from the 3 index and end in the 97th index for this case of 100

for i in range(3, len(df) - 3):
   current_high  = df['high'].iloc[i]
   current_low = df['low'].iloc[i]
   
  #  i.e index-1(1st candle), index-2 (2nd candle), index-3 (3rd candle) all to the left 
   left_check_high = current_high > df['high'].iloc[i-1] and current_high > df['high'].iloc[i-2] and current_high > df['high'].iloc[i-3]
   right_check_high = current_high > df['high'].iloc[i+1] and current_high > df['high'].iloc[i+2] and current_high > df['high'].iloc[i+3] 
  
   left_check_low = current_low < df['low'].iloc[i-1] and current_low < df['low'].iloc[i-2] and current_low < df['low'].iloc[i-3]
   right_check_low = current_low < df['low'].iloc[i+1] and current_low < df['low'].iloc[i+2] and current_low < df['low'].iloc[i+3] 
  
  
  #  current high has to beat the 3 candles on the left and three on the right
   if  left_check_high and right_check_high :
    swing_highs.append({"index":i, "price":current_high,"time":df['timestamp'].iloc[i]})
 
  #  current low  has to beat the 3 candles on the left and three on the right
   if  left_check_low and right_check_low :
    swing_lows.append({"index":i,"price":current_low, "time":df['timestamp'].iloc[i]})
    


# finding Break in structure for bullish 
for swing_high in swing_highs:
  for j in range(swing_high['index'], len(df)):
    if df['close'].iloc[j] > swing_high['price']:
       print(f"Bullish BOS at index {j}, price {df['close'].iloc[j]}, time {df['timestamp'].iloc[j]}")
       break
     
     
for swing_low in swing_lows:
  for j in range(swing_low['index'], len(df)):
    if df['close'].iloc[j] < swing_low['price']:
      print(f"Bearish BOS at index {j}, price {df['close'].iloc[j]}, time {df['timestamp'].iloc[j]} ")
      break