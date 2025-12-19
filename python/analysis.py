
import pandas as pd
df = pd.read_csv("data/orders_data.csv")
print(df.groupby("status")["processing_time"].mean())
