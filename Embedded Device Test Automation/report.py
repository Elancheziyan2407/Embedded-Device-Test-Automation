import pandas as pd

data = {
    "Test":["LED_ON","LED_OFF","TEMP"],
    "Result":["PASS","PASS","PASS"]
}

df = pd.DataFrame(data)

df.to_excel(
    "reports/results.xlsx",
    index=False
)
