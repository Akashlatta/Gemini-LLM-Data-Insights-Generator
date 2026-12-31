import pandas as pd
import numpy as np
from google import genai

client = genai.Client(api_key="GEMINI-API-KEY")

df = pd.read_csv("sales.csv")
print(df)

summary = f"""
Mean Advertising: {np.mean(df['Advertising'])}
Mean Sales: {np.mean(df['Sales'])}
Correlation: {df['Advertising'].corr(df['Sales'])}
Covariance: {df['Advertising'].cov(df['Sales'])}
"""
print(summary)
prompt = f"You are a Data Analyst. Analyze this summary and give 3 clear insights in English only: {summary}"
response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
print(response.text)