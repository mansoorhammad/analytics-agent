from openai import OpenAI
import json
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

memory = []


def plan_actions(query):

    system_prompt = """
        You are an analytical AI assistant.
        You can use the following tools:
        
        - load_excel(filename)
        - load_csv(filename)
        - summarize_dataset(df)
        - calculate_average(df, column)
        - generate_plot(df, x_column, y_column)
        - run_sql_query(connection_string, query)
        
        Your task:
        - Decide step-by-step which tool(s) to use to answer the user's query
        - Return a JSON array of steps like:
        [
          {"tool": "run_sql_query", "args": {"connection_string": "mydb.sqlite", "query": "SELECT * FROM sales"}},
          {"tool": "calculate_average", "args": {"df": "result_of_previous_step", "column": "Revenue"}}
        ]
        - Use "df" to refer to the DataFrame returned by previous tool calls
        - Do not make up data
        """
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": query},
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0
    )

    plan_text = response.choices[0].message.content

    try:
        plan = json.loads(plan_text)
    except:
        plan = []

    return plan
