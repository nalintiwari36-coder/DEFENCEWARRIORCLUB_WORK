import csv
import sys


def sort_club_members(input_file: str, output_file: str = "sorted_members.csv"):
    members = []

    try:
        with open(input_file, mode="r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            
            
            fieldnames = {name.strip().lower(): name for name in (reader.fieldnames or [])}
            name_col = fieldnames.get("name")
            batch_col = fieldnames.get("batch year") or fieldnames.get("batch")

            if not name_col or not batch_col:
                raise ValueError("CSV must contain 'Name' and 'Batch Year' columns.")

            for row in reader:
                name = row[name_col].strip()
                batch_raw = row[batch_col].strip()

                if not name or not batch_raw:
                    continue  # Skip empty rows

                try:
                    batch_year = int(batch_raw)
                except ValueError:
                    print(f"Skipping invalid batch year for '{name}': {batch_raw}")
                    continue

                members.append({"Name": name, "Batch Year": batch_year})

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        sys.exit(1)

    
    members.sort(key=lambda m: (m["Batch Year"], m["Name"].lower()))

    
    print("\nSorted Club Members List:")
    print("-" * 38)
    print(f"{'Batch':<10} | {'Member Name'}")
    print("-" * 38)
    for member in members:
        print(f"{member['Batch Year']:<10} | {member['Name']}")
    print("-" * 38)
    print(f"Total members processed: {len(members)}\n")

    
    with open(output_file, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Batch Year"])
        writer.writeheader()
        writer.writerows(members)

    print(f"Saved sorted list to '{output_file}'.")


if __name__ == "__main__":
    sort_club_members("members.csv")