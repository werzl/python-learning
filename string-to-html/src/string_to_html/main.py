# Write me a function that takes the following:

# Example Input:
input_str = """
Here is a ~bold phrase~ with a break.
This is a new sentence.

Now a list:
* Item 1
  * Sub-item A
  * Sub-Item B
* Item 2
This is a new paragraph.
"""

# And returns:

# Example Output:

# <p>Here is a <strong>bold phrase</strong> with a break.<br>This is a new
# sentence.</p>
# <p>Now a list:</p>
# <ul>
# <li>Item 1 </li>
# <ul>
# <li>Sub-item A</li>
# <li>Sub-item B</li>
# </ul>
# <li>Item 2 </li>
# </ul>
# <p>This is a new paragraph.</p>

def main(input: str):
    split = input.split("\n")
    combined: str = ""

    for line in split:
        line = line.replace("~", "<strong>", 1)
        line = line.replace("~", "</strong>", 1)
        if line.strip() == "":
            continue
        if line.startswith("*"):
            #print(f"<li>{line.lstrip('*')}</li>")
            line = f"<li>{line.lstrip('*')}</li>"
        else:
            #print(f"<p>{line}</p>")
            line = f"<p>{line}</p>"
        
        combined += f"{line}\n"

    print(combined + "\n")
    #print(combined.find("<li>"))

    li_pos = combined.find("<li>")
    print(li_pos)
    print(combined[:li_pos] + "<ul>\n" + combined[li_pos:])
    
    print(combined[:li_pos] + "<ul>\n" + combined[li_pos:])

main(input_str)


# TODO:
# <strong> only replaces 1st occurence (potentially regex)
# add <ul> tags
# wrapping <p> tags
# line breaks
# sublists