import argparse
from log_analyzer import LogAnalyzer


def main():
    """
    Main function to handle command-line arguments and run the log analyzer.
    """
    parser = argparse.ArgumentParser(description="A command-line log file analyzer.")
    parser.add_argument("file", help="Path to the log file to analyze.")
    parser.add_argument("--save-counts", action="store_true", help="Save log counts to a JSON file.")
    parser.add_argument("--keyword", type=str, help="Filter logs by a keyword in the message.")
    parser.add_argument("--date", type=str, help="Filter logs by date (YYYY-MM-DD).")
    parser.add_argument("--plot", action="store_true", help="Generate a bar chart visualization of log levels.")
    parser.add_argument("--summary", action="store_true", help="Generate a summary report.")

    args = parser.parse_args()

    analyzer = LogAnalyzer()
    if not analyzer.parse_log_file(args.file):
        return

    if args.summary:
        summary = analyzer.generate_summary_report()
        print("\n--- Summary Report ---")
        for key, value in summary.items():
            if isinstance(value, dict):
                print(f"{key}:")
                for sub_key, sub_value in value.items():
                    print(f"  - {sub_key}: {sub_value}")
            elif isinstance(value, list):
                print(f"{key}:")
                for item in value:
                    print(f"  - {item}")
            else:
                print(f"{key}: {value}")
        print("----------------------\n")

    if args.keyword or args.date:
        filtered_logs = analyzer.filter_logs(keyword=args.keyword, date=args.date)
        print("\n--- Filtered Logs ---")
        if filtered_logs:
            for log in filtered_logs:
                print(f"[{log['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}] [{log['level']}] {log['message']}")
        else:
            print("No logs matched the filter criteria.")
        print("---------------------\n")

    if args.save_counts:
        analyzer.save_counts_to_json("log_counts.json")

    if args.plot:
        analyzer.visualize_logs("log_frequency.png")


if __name__ == "__main__":
    main()
