import pandas as pd
from helper import tools

def execute_plan(plan):
    last_df = None
    results = []

    for step in plan:
        tool_name = step.get("tool")
        args = step.get("args", {})

        # Replace "df" strings with actual DataFrame from previous step
        for k, v in args.items():
            if v == "df":
                args[k] = last_df

        if tool_name in tools:
            result = tools[tool_name](**args)
            results.append(result)

            # If result is a DataFrame, store it for next step
            if isinstance(result, pd.DataFrame):
                last_df = result

                print(f"\n[Executed {tool_name}]")
                print(result.head())
        else:
            results.append(f"Tool {tool_name} not found")

    return results
