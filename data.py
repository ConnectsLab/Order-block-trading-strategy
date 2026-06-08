# Function to fetch the candle stick data of a security 
import ccxt
import pandas as pd

def load_data(symbol,limit,timeframe):
  
  binance = ccxt.binance()
  
    # returns a list  
  response = binance.fetch_ohlcv(symbol,timeframe=timeframe,limit=limit)
  # transform the list into a dataframe
  df = pd.DataFrame(response)
  
  # rename the column 
  df.columns =  ["timestamp","open","high","low","close","volume"]
  
  # format the timestamp
  df['timestamp'] =pd.to_datetime(df["timestamp"], unit='ms')
  
  return df

  
  

