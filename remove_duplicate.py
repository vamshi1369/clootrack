import csv

class RemoveDuplicates:
    def __init__(self):
        self.seen = set()  # To track unique 'url_id' values

    def read_csv(self):
        with open("boston_data.csv", 'r', encoding='utf-8') as infile, \
             open("boston_update.csv", 'w', newline='', encoding='utf-8') as outfile:

            dict_reader = csv.DictReader(infile)
            fieldnames = dict_reader.fieldnames  # Extract header from input file

            # Initialize DictWriter with fieldnames
            dict_writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            dict_writer.writeheader()  # Write header to output file

            for row in dict_reader:
                url_id = row["url_id"]
                if url_id not in self.seen:
                    dict_writer.writerow(row)  # Write unique rows to output
                    self.seen.add(url_id)  # Mark this url_id as seen

if __name__ == "__main__":
    remover = RemoveDuplicates()
    remover.read_csv()
