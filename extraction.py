import sys
import os
import json
from utils.parser import extract_info

def main():
    if len(sys.argv) < 2:
        print("Usage: python extraction.py <path_to_sql_file>")
        return

    input_file = sys.argv[1]

    if not os.path.exists(input_file):
        print(f"File not found: {input_file}")
        return

    with open(input_file, "r") as f:
        sql_text = f.read()

    extracted = extract_info(sql_text)

    os.makedirs("output", exist_ok=True)

    base_name = os.path.basename(input_file)
    output_name = os.path.splitext(base_name)[0] + ".json"

    output_path = os.path.join("output", output_name)
    with open(output_path, "w") as f:
        json.dump(extracted, f, indent=4)

    print(f"Extraction complete → {output_path}")

if __name__ == "__main__":
    main()
