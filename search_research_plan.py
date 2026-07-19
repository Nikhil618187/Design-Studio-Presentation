import sys

keywords = ["mechanical", "physical", "properties", "ductility", "elasticity", "toughness", "fatigue", "density", "thermal", "fire", "conductivity", "corrosion", "advantages", "limitations", "applications"]

with open("C:/Users/Nikhil/Desktop/PPT/research_plan_extracted.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

output = []
output.append(f"Total lines in file: {len(lines)}")
for idx, line in enumerate(lines):
    line_lower = line.lower()
    if "=== page" in line_lower:
        output.append(f"Line {idx+1}: {line.strip()}")
    for kw in keywords:
        if kw in line_lower and len(line.strip()) < 120:
            output.append(f"Line {idx+1} ({kw}): {line.strip()}")
            break

with open("C:/Users/Nikhil/Desktop/PPT/search_results.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(output))

print("Search results saved to search_results.txt")
