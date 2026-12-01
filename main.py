import argparse
import json
from pathlib import Path
from courier.planner import create_plan
from courier.report import show_report, show_menu

def run_file(filename):
    with open(filename, encoding="utf-8") as f:
        data = json.load(f)
    plan = create_plan(data)
    show_report(data, plan)

def main():
    parser = argparse.ArgumentParser(description="Mini-Courier Planner")
    parser.add_argument("--data", help="JSON dataset path")
    parser.add_argument("--benchmark", action="store_true")
    args = parser.parse_args()
    if args.benchmark:
        from benchmark import run_benchmarks
        run_benchmarks()
        return
    if args.data:
        run_file(args.data)
        return
    sample = Path(__file__).parent / "data" / "sample_parcels.json"
    while True:
        show_menu()
        choice = input("Select 1-4: ").strip()
        try:
            if choice == "1":
                run_file(sample)
            elif choice == "2":
                run_file(input("JSON file path: ").strip().strip('"'))
            elif choice == "3":
                from benchmark import run_benchmarks
                run_benchmarks()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Please choose 1, 2, 3, or 4.")
        except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
            print("Unable to create plan:", exc)

if __name__ == "__main__":
    main()
