import csv

def hello_world():
    print("Hello, World!")


def read_csv_to_array(file_path):
    """
    Open a CSV file and return its contents as a 2D array.
    
    Args:
        file_path (str): Path to the CSV file
        
    Returns:
        list: List of rows, where each row is a list of cell values
    """
    data = []
    with open(file_path, 'r', encoding='utf-8') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            data.append(row)
    return data


if __name__ == "__main__":
    hello_world()
