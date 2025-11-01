import csv
import json
from pathlib import Path


class ReportManager:
    def __init__(self, path="report/findings.json"):
        #Initialize with a default JSON report path
        self.output_path = Path(path)

    def save(self, findings):
        #ensure the directory exits
        self.output_path.parent.mkdir(parents=True, exist_ok=True)


        #write findings to JSON file with pretty formatting
        with open(self.output_path, 'w') as f:
            json.dump(findings, f, indent=2)

        print(f"[+] Report saved to {self.output_path}")

    def save_csv(self, findings, path="report/findings.csv"):
        #if no findings, skip CSV creation
        if not findings:
            print("No findings to save as CSV.")
            return

        #collect all keys from findngs for CSV header
        keys = set()
        for finding in findings:
            keys.update(finding.keys())
        keys = list(keys) #convert to list for DictWriter fieldnames

        csv_path = Path(path)
        csv_path.parent.mkdir(parents=True, exist_ok=True)

        #write findings to CSV file
        with open(csv_path, 'w', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=keys)
            writer.writeheader()
            for row in findings:
                # convert list or dicts to JSON for csv compatability
                safe_row = {k: (json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in row.items()}
                writer.writerow(safe_row)
        print(f"[+] CSV report saved to {csv_path}")
