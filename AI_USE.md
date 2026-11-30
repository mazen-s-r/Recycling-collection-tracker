# AI Use Log

Mazen Rahme

### Reading and Writing Text Files
- **Tool used:** Gemini
- **Question asked:** How do I save data to a local text file and read it back line by line in Python?
- **Help received:** Explained how `open()` works with `"w"` and `"r"` modes, how to write lines with `f.write()`, how to loop over a file with `for line in f:`, and how to close it with `f.close()`.
- **Work done myself:** Designed the format (`R,...` and `T,...`) for `data.txt`, wrote the `DataFile` class (`save()` and `load()`), recreated the `CollectionRecord` and `GroupTarget` objects from the split lines, and tested saving and reloading.

### Handling Invalid Number Input and Missing Files (`try` / `except`)
- **Tool used:** Gemini
- **Question asked:** My program crashes with `ValueError` when the user types letters instead of a number, and `FileNotFoundError` when loading a file that does not exist. Help fix those errors in Python
- **Help received:** Explained the basic structure of `try` and `except ValueError:` / `except FileNotFoundError:` blocks so the program can print a message instead of crashing.
- **Work done myself:** Wrote the `get_num()` helper loop to re-prompt on invalid numeric input, added error handling inside `DataFile.load()`, and tested both cases with invalid text and a missing filename.

### Joining a List of Strings for Display
- **Tool used:** Gemini
- **Question asked:** How can I print a Python list of group names separated by commas without the square brackets and quotes?
- **Help received:** Explained how `", ".join(list_name)` combines a list of strings into one readable string.
- **Work done myself:** Used it in the menu output for Feature 2 (`week_summary`) to display all tied top groups cleanly and verified it with a tie test case.

### Some English and Grammar help
- **Tool used:** Gemini
- **Help recieved:** Used also Gemini for some Grammar corrections to write proper paragraphs in some places, but the uses here were very little
- It was also used to teach me how to use GitHub properly because I have never used it before

### Help in resolving some basic and stupid errors in several places in the code
- **Tool used:** Gemini
- **Help recieved:** Gemini was used to fix some errors occuring due to indentation mistakes, punctuation, typos etc.
