import sys

with open("c:/Users/Nikhil/Desktop/PPT/steel_research.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

output = []
current_page = ""

for line in lines:
    line_str = line.strip()
    if line_str.startswith("--- PAGE"):
        current_page = line_str
        output.append(f"\n{current_page}:")
    elif len(line_str) > 3:
        # Check if line looks like a title/heading/bullet point
        if (len(line_str) > 10 and 
            (line_str.isupper() or 
             line_str.startswith("●") or 
             line_str.endswith(":") or 
             "Process" in line_str or 
             "Steel" in line_str or 
             "Innovation" in line_str or 
             "Takeaway" in line_str or
             "History" in line_str or
             "Evolution" in line_str or
             "Manufacturing" in line_str or
             "Property" in line_str or
             "Application" in line_str or
             "Component" in line_str or
             "Truss" in line_str or
             "Tectonics" in line_str or
             "Architectural" in line_str or
             line_str.startswith("1.") or
             line_str.startswith("2.") or
             line_str.startswith("3.") or
             line_str.startswith("4.") or
             line_str.startswith("5.") or
             line_str.startswith("6."))):
            output.append(f"  {line_str}")

with open("c:/Users/Nikhil/Desktop/PPT/headings.txt", "w", encoding="utf-8") as f_out:
    f_out.write("\n".join(output))

print("Headings written to headings.txt")
