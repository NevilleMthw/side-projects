# 1. Import the built-in csv module
# 2. Open 'vllm_logs.csv' in read mode
# 3. Create an empty list to store valid confidence scores
# 4. Loop through every row in the csv file
# 5. If the 'error_flag' in a row is 'True', skip that row entirely
# 6. Otherwise, grab the 'confidence_score', turn it into a float (decimal), and add it to our list
# 7. Calculate the average of all the valid confidence scores
# 8. Print the final average to the terminal

import csv
from statistics import mean


def pipeline_handling(csv_filename: str, column: str, value: str) -> float:
    conf_scores: list = []
    with open(csv_filename, "r") as csv_file:
        # Using DictReader we can get the column names and then append to the list
        csv_read = csv.DictReader(csv_file)
        for x in csv_read:
            if x[column] == value:
                conf_scores.append(float(x["confidence_score"]))

    return mean(conf_scores)


print(pipeline_handling("rawdata.csv", "error_flag", "True"))
