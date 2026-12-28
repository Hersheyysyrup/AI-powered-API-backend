COLUMNS = {
    "Type": "type",
    "Air temperature [K]": "air_temp",
    "Process temperature [K]": "process_temp",
    "Rotational speed [rpm]": "speed",
    "Torque [Nm]": "torque",
    "Tool wear [min]": "tool_wear",
}

def prepare(df):
    X = df.rename(columns=COLUMNS)[list(COLUMNS.values())].copy()
    X["type"] = X["type"].map({"L": 0, "M": 1, "H": 2})
    return X