Python Log File Analyzer
This project is a command-line utility for analyzing log files. It's written in an object-oriented style, providing a LogAnalyzer class that can parse log files, count entries, filter by keywords, and generate reports and visualizations.

Features
Log Parsing: Reads log files and extracts timestamp, level, and message.

Log Counting: Counts entries by log level (INFO, ERROR, WARNING).

Data Filtering: Filters logs based on keywords or specific dates.

Summary Report: Generates a report with total entries, first/last log, and common errors.

Visualization: Creates a bar chart of log frequency using matplotlib.

JSON Output: Saves log counts to a JSON file.

Getting Started
Prerequisites
You'll need Python 3.6 or newer. The program also requires the matplotlib library for visualization.

You can install the required package using pip:

pip install matplotlib

Log File Format
The parser is designed to handle log files with the following line format:

[YYYY-MM-DD HH:MM:SS,sss] [LEVEL] Message goes here.
[2024-09-22 10:30:01,123] [INFO] Application started successfully.
[2024-09-22 10:30:05,456] [WARNING] Low disk space on drive C:.
[2024-09-22 10:30:10,789] [ERROR] Failed to connect to the database.
[2024-09-22 10:30:12,101] [INFO] User 'admin' logged in.
[2024-09-22 10:30:15,222] [ERROR] File not found: settings.json.

The timestamp part can optionally exclude microseconds (,sss).

Usage
The program is run from the command line using the main.py script. The only required argument is the path to your log file.

python main.py my_application.log

Command-line Arguments
<file>: The path to the log file to be analyzed.

--summary: Generates and prints a summary report.

--save-counts: Saves the log counts to log_counts.json.

--keyword <keyword>: Filters logs that contain the specified keyword in the message. The search is case-insensitive.

--date <YYYY-MM-DD>: Filters logs by a specific date.

--plot: Generates a bar chart of log frequencies and saves it as log_frequency.png.

Examples
1. Basic Analysis & Summary

python main.py my_log.log --summary

2. Filter Logs by Keyword and Date

python main.py my_log.log --keyword "database" --date "2024-09-22"

3. Generate a Plot

python main.py my_log.log --plot

Further Enhancements
The current implementation provides a solid foundation. You can extend it further by:

Adding support for different log file formats.

Implementing a simple graphical user interface (GUI) using a library like Tkinter or PyQt.

Handling more log levels (e.g., DEBUG, FATAL).

Adding more advanced statistical analysis.
