# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 4
# Question Number: 4.1


from collections import Counter
from datetime import datetime

sample_logs = [
    "2026-12-18 09:00:00 INFO Server started successfully",
    "2026-12-18 09:02:00 INFO User login successful",
    "2026-12-18 09:03:00 WARNING High memory usage detected",
    "2026-12-18 09:04:00 ERROR Database connection failed",
    "2026-12-18 09:05:00 INFO Request processed",
    "2026-12-18 09:06:00 INFO User logout successful",
    "2026-12-18 09:07:00 WARNING Disk space is low",
    "2026-12-18 09:08:00 ERROR File not found",
    "2026-12-18 09:09:00 INFO Backup completed",
    "2026-12-18 09:10:00 INFO Request processed",
    "2026-12-18 09:11:00 WARNING Network delay detected",
    "2026-12-18 09:12:00 INFO Server is running",
    "2026-12-18 09:13:00 ERROR Authentication failed",
    "2026-12-18 09:14:00 INFO User login successful",
    "2026-12-18 09:15:00 INFO Cache cleared",
    "2026-12-18 09:16:00 WARNING CPU usage is high",
    "2026-12-18 09:17:00 ERROR Service unavailable",
    "2026-12-18 09:18:00 INFO Request processed",
    "2026-12-18 09:19:00 INFO Server started successfully",
    "2026-12-18 09:20:00 WARNING Too many requests"
]

# Write mode: create a sample log file with 20 records.
with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

# Read mode: analyze the log.
with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()
for line in lines:
    for level in severity:
        if f" {level} " in line:
            severity[level] += 1
    word_counter.update(word.lower() for word in line.split())

total_words = sum(len(line.split()) for line in lines)
total_chars = sum(len(line) for line in lines)
top_words = [(word, count) for word, count in word_counter.most_common()
             if word not in {"2026-12-18", "09:00:00"}][:5]

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 35,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_chars}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "",
    "Top 5 frequent words:"
]
report.extend(f"{word}: {count}" for word, count in top_words)

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# Append mode: record each execution.
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("\nFiles created: server.log, report.txt, audit.txt")
