from executor import execute_plan
from planner import plan_actions, memory

def main():
    print("Type 'exit' to quit.\n")

    while True:
        query = input("\nYou: ")
        if query.lower() == "exit":
            break

        memory.append({"role": "user", "content": query})

        plan = plan_actions(query)
        if not plan:
            print("Agent could not generate a plan.")
            continue

        print("\nAgent is executing plan...")
        results = execute_plan(plan)

        memory.append({"role": "assistant", "content": str(results)})


if __name__ == "__main__":
    main()
