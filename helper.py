import pandas as pd
import matplotlib.pyplot as plt
import psycopg2
import os

# CSV / Excel load tool
def load_excel(filename):
    df = pd.read_excel(filename)
    return df

def load_csv(filename):
    df = pd.read_csv(filename)
    return df

# summarize a DataFrame
def summarize_dataset(df):
    return df.describe().to_string()

# calculates the average of a column
def calculate_average(df, column):
    return df[column].mean()

# generates a plot based on the provided CSV
def generate_plot(df, x_column, y_column, filename="plot.png"):
    df.plot(x=x_column, y=y_column)
    plt.savefig(filename)
    return f"Plot saved to {filename}"

# allows the agent to execute SQL queries
def run_sql_query(query):
    connection_string = f"postgresql://{os.getenv('PG_USER')}:{os.getenv('PG_PASS')}@{os.getenv('PG_HOST')}:{os.getenv('PG_PORT')}/{os.getenv('PG_DB')}"
    conn = psycopg2.connect(connection_string)
    try:
        df = pd.read_sql_query(query, conn)
    finally:
        conn.close()
    return df

tools = {
    "load_excel": load_excel,
    "load_csv": load_csv,
    "summarize_dataset": summarize_dataset,
    "calculate_average": calculate_average,
    "generate_plot": generate_plot,
    "run_sql_query": run_sql_query,
}
