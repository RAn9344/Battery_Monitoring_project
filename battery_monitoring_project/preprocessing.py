import pandas as pd

def preprocess_data(filepath):

    df = pd.read_csv(filepath)
    df = df.drop_duplicates()
    df = df.dropna()

    X = df[[
        "Temperature",
        "Humidity",
        "Solar_Voltage",
        "Battery_Voltage"
    ]]

    y = df["Charging_Speed(0=Slow,1=Medium,2=Fast)"]

    return X, y