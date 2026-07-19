with open("c:/Users/Nikhil/Desktop/PPT/steel_research.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Let's find where PAGE 28 starts
idx = text.find("--- PAGE 28 ---")
if idx != -1:
    with open("c:/Users/Nikhil/Desktop/PPT/slides_output.txt", "w", encoding="utf-8") as f_out:
        f_out.write(text[idx:])
    print("Slide output written to slides_output.txt")
else:
    print("PAGE 28 not found")
