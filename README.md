# Gemini LLM AI Data Insights Generator

A Python tool that accepts Excel/CSV files and generates automated data insights.

## Features
- Cleans data and calculates statistics such as mean and correlation using Pandas
- Uses Gemini API prompts to produce plain-English summaries
- Gives recommendations from the data

## Tech Stack
Python, Pandas, NumPy, Gemini API

## How to Run
1. Install packages: `pip install pandas numpy google-genai openpyxl`
2. In `main.py`, replace `GEMINI-API-KEY` with your own Gemini API key
3. Run: `python main.py`
