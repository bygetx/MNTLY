import os
import json

def get_all_files(directory):
  """Get all files of a given file type in a directory."""
  all_files = []
  for file in os.listdir(directory):
    if file.startswith("all in"):
      all_files.append(os.path.join(directory, file))
  return all_files

def read_json_file(file_path):
  """Read a JSON file and return the data as a dictionary."""
  with open(file_path, "r") as f:
    data = json.load(f)
  return data

def save_json_file(data, file_path):
  """Save a JSON file."""
  with open(file_path, "w") as f:
    json.dump(data, f)


def main():
  
  """The main function."""
  directory = "artifacts"

  # Get all files of the given file type in the directory.
  all_files = get_all_files(directory)
  print(f"all files are :\n{all_files}\n")
  # Initialize a list to store the data from all files.
  all_data = []

  # Iterate over all files and read the data as a dictionary.
  for file in all_files:
    data = read_json_file(file)
    all_data += data
    print(len(all_data))
    pass
  save_json_file(all_data , os.path.join("artifacts" , "edamam_final_version.json"))


if __name__ == "__main__":
  main()