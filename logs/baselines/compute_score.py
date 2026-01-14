from helper.get_bug_info import get_bug_info

p,b,_,_,_ = get_bug_info()
from collections import Counter

import json
import csv

def open_file_by_key(key):
    target = {
        "0": "baselines/auto_result.json",
        "1": "baselines/DebugResult_d4j140_GPT35.csv",
        "2": "baselines/grace_result_dict.json"
    }

    if key not in target:
        raise ValueError(f"Invalid key: {key}. Choose from {list(target.keys())}")

    filename = target[key]

    try:
        if filename.endswith(".json"):
            with open(filename, "r", encoding="utf-8") as f:
                return json.load(f)
        elif filename.endswith(".csv"):
            with open(filename, "r", encoding="utf-8") as f:
                reader = csv.reader(f)
                return [row for row in reader]  # Returns a list of rows
        else:
            raise ValueError("Unsupported file format")
    except FileNotFoundError:
        print(f"File {filename} not found.")
        return None
    except Exception as e:
        print(f"Error opening file {filename}: {e}")
        return None

def compute_score(data,key):
    if key=="0":
        acc1=acc3=acc5=0
        min_ranks_chart = []
        min_ranks_closure = []
        min_ranks_lang = []
        min_ranks_time = []
        min_ranks_math = []
        total = 0
        for i in range(len(p)):
            total +=1
            if "buggy_methods" in data and f"{p[i]}_{b[i]}" in data["buggy_methods"]:
                single_data = data["buggy_methods"][f"{p[i]}_{b[i]}"]
                if single_data and any('autofl_rank' in entry for entry in single_data.values()):
                    min_autofl_rank = min(entry['autofl_rank'] for entry in single_data.values() if 'autofl_rank' in entry)
                    if p[i] == "Chart":
                        min_ranks_chart.append(min_autofl_rank)
                    elif p[i] == "Closure":
                        min_ranks_closure.append(min_autofl_rank)
                    elif p[i] == "Lang":
                        min_ranks_lang.append(min_autofl_rank)
                    elif p[i] == "Time":
                        min_ranks_time.append(min_autofl_rank)
                    elif p[i] == "Math":
                        min_ranks_math.append(min_autofl_rank)

        # Compute accuracy for each category
        def compute_acc(ranks):
            acc1 = sum(1 for rank in ranks if rank == 1)
            acc3 = sum(1 for rank in ranks if 1 <= rank <= 3)
            acc5 = sum(1 for rank in ranks if 1 <= rank <= 5)
            return acc1, acc3, acc5

        # Print results per project
        for project_name, min_ranks in [
            ("Chart", min_ranks_chart),
            ("Closure", min_ranks_closure),
            ("Lang", min_ranks_lang),
            ("Time", min_ranks_time),
            ("Math", min_ranks_math)
        ]:
            acc1, acc3, acc5 = compute_acc(min_ranks)
            print(f"{project_name} acc1:", acc1)
            print(f"{project_name} acc3:", acc3)
            print(f"{project_name} acc5:", acc5)

        print("Total:", total)

    elif key == "1":
        acc1 = acc3 = acc5 = 0
        min_ranks_chart = []
        min_ranks_closure = []
        min_ranks_lang = []
        min_ranks_time = []
        min_ranks_math = []
        total = 0

        for row in data:
            project = row[0]  # Extract project
            bug_id = row[1]   # Extract bug_id
            method_rank = row[3]

            for i in range(len(p)):
                if project == p[i] and bug_id == b[i]:
                    total += 1
                    if method_rank.isdigit():
                        rank = int(method_rank)

                        # Append to the corresponding project list
                        if project == "Chart":
                            min_ranks_chart.append(rank)
                        elif project == "Closure":
                            min_ranks_closure.append(rank)
                        elif project == "Lang":
                            min_ranks_lang.append(rank)
                        elif project == "Time":
                            min_ranks_time.append(rank)
                        elif project == "Math":
                            min_ranks_math.append(rank)

    # Function to compute accuracy metrics
        def compute_acc(ranks):
            acc1 = sum(1 for rank in ranks if rank == 1)
            acc3 = sum(1 for rank in ranks if 1 <= rank <= 3)
            acc5 = sum(1 for rank in ranks if 1 <= rank <= 5)
            return acc1, acc3, acc5

    # Print results for each project
        for project_name, min_ranks in [
            ("Chart", min_ranks_chart),
            ("Closure", min_ranks_closure),
            ("Lang", min_ranks_lang),
            ("Time", min_ranks_time),
            ("Math", min_ranks_math)
        ]:
            acc1, acc3, acc5 = compute_acc(min_ranks)
            print(f"{project_name} acc1:", acc1)
            print(f"{project_name} acc3:", acc3)
            print(f"{project_name} acc5:", acc5)

        print("Total:", total)


    elif key == "2":
        acc1 = acc3 = acc5 = 0
        min_ranks_chart = []
        min_ranks_closure = []
        min_ranks_lang = []
        min_ranks_time = []
        min_ranks_math = []
        total = 0

        for i in range(len(p)):
            total += 1
            if p[i] in data and b[i] in data[p[i]]:
                min_rank = data[p[i]][b[i]]["rank"]

                # Append to the corresponding list based on project name
                if p[i] == "Chart":
                    min_ranks_chart.append(min_rank)
                elif p[i] == "Closure":
                    min_ranks_closure.append(min_rank)
                elif p[i] == "Lang":
                    min_ranks_lang.append(min_rank)
                elif p[i] == "Time":
                    min_ranks_time.append(min_rank)
                elif p[i] == "Math":
                    min_ranks_math.append(min_rank)

    # Compute accuracy for each category
        def compute_acc(ranks):
            acc1 = sum(1 for rank in ranks if rank == 1)
            acc3 = sum(1 for rank in ranks if 1 <= rank <= 3)
            acc5 = sum(1 for rank in ranks if 1 <= rank <= 5)
            return acc1, acc3, acc5

    # Print results for each project
        for project_name, min_ranks in [
            ("Chart", min_ranks_chart),
            ("Closure", min_ranks_closure),
            ("Lang", min_ranks_lang),
            ("Time", min_ranks_time),
            ("Math", min_ranks_math)
        ]:
            acc1, acc3, acc5 = compute_acc(min_ranks)
            print(f"{project_name} acc1:", acc1)
            print(f"{project_name} acc3:", acc3)
            print(f"{project_name} acc5:", acc5)

        print("Total:", total)



#key
#0 = autofl
#1 = agentfl
#2 = GRACE

key = "1"
data = open_file_by_key(key)  # Opens auto_result.json
compute_score(data,key)
count_p = dict(Counter(p))
#print(count_p)
