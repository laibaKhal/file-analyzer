import re
import json
from collections import Counter, defaultdict
import matplotlib.pyplot as plt
from datetime import datetime


class LogAnalyzer:
    """
    A class to parse, analyze, and visualize data from log files.
    """

    def __init__(self):
        self.logs = []
        self.log_counts = Counter()
        self.parsed_logs_by_level = defaultdict(list)
        # Regex to match log lines.
        # Captures: timestamp, level (INFO, WARNING, ERROR), and message.
        # This regex assumes a format like: [YYYY-MM-DD HH:MM:SS,sss] [LEVEL] Message
        self.log_pattern = re.compile(r"^\[(.*?)\] \[(INFO|WARNING|ERROR)\] (.*)$")

    def parse_log_file(self, file_path):
        """
        Parses a log file line by line, extracting relevant information.
        Handles malformed lines by skipping them.
        """
        self.logs = []
        self.log_counts = Counter()
        self.parsed_logs_by_level = defaultdict(list)

        print(f"Parsing log file: {file_path}")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    match = self.log_pattern.match(line.strip())
                    if match:
                        timestamp_str, level, message = match.groups()

                        try:
                            timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S,%f")
                        except ValueError:
                            # Handle cases where microsecond is missing
                            timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")

                        log_entry = {
                            "timestamp": timestamp,
                            "level": level,
                            "message": message
                        }
                        self.logs.append(log_entry)
                        self.log_counts[level] += 1
                        self.parsed_logs_by_level[level].append(log_entry)
                    else:
                        print(f"Warning: Skipped malformed line: {line.strip()}")
            print(f"Parsing complete. Found {len(self.logs)} log entries.")
        except FileNotFoundError:
            print(f"Error: The file at {file_path} was not found.")
            return False
        except Exception as e:
            print(f"An error occurred while reading the file: {e}")
            return False
        return True

    def count_logs(self):
        """
        Returns a dictionary with the count of each log level.
        """
        return dict(self.log_counts)

    def save_counts_to_json(self, output_path):
        """
        Saves the log counts to a JSON file.
        """
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(self.count_logs(), f, indent=4)
            print(f"Log counts saved to {output_path}")
        except Exception as e:
            print(f"Error saving JSON file: {e}")

    def filter_logs(self, keyword=None, date=None):
        """
        Filters logs by a keyword in the message or by date.

        Args:
            keyword (str): The keyword to search for in log messages (case-insensitive).
            date (str): The date to filter by, in 'YYYY-MM-DD' format.

        Returns:
            list: A list of log entries that match the filter criteria.
        """
        filtered_logs = []
        for log in self.logs:
            matches_keyword = True
            matches_date = True

            if keyword:
                if keyword.lower() not in log["message"].lower():
                    matches_keyword = False

            if date:
                log_date_str = log["timestamp"].strftime("%Y-%m-%d")
                if log_date_str != date:
                    matches_date = False

            if matches_keyword and matches_date:
                filtered_logs.append(log)

        return filtered_logs

    def generate_summary_report(self):
        """
        Generates a summary report of the log data.

        Returns:
            dict: A dictionary containing summary statistics.
        """
        if not self.logs:
            return {"message": "No logs to summarize."}

        total_entries = len(self.logs)
        first_log = self.logs[0]["timestamp"].strftime("%Y-%m-%d %H:%M:%S")
        last_log = self.logs[-1]["timestamp"].strftime("%Y-%m-%d %H:%M:%S")

        # Count the top 5 most common ERROR messages
        error_messages = [log["message"] for log in self.parsed_logs_by_level["ERROR"]]
        common_errors = Counter(error_messages).most_common(5)

        summary = {
            "total_entries": total_entries,
            "first_log_entry": first_log,
            "last_log_entry": last_log,
            "log_counts_by_level": self.count_logs(),
            "common_errors": common_errors
        }
        return summary

    def visualize_logs(self, output_path="log_frequency.png"):
        """
        Creates a bar chart of log frequencies and saves it to a file.
        Requires matplotlib to be installed.
        """
        if not self.log_counts:
            print("No log data to visualize. Please parse a file first.")
            return

        levels = list(self.log_counts.keys())
        counts = list(self.log_counts.values())

        plt.figure(figsize=(10, 6))
        plt.bar(levels, counts, color=['skyblue', 'orange', 'salmon'])
        plt.xlabel("Log Level")
        plt.ylabel("Number of Entries")
        plt.title("Log Entry Frequency by Level")
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.savefig(output_path)
        print(f"Log frequency chart saved to {output_path}")
