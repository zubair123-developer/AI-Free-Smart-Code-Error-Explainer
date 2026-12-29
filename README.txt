AI-Free Smart Code Error Explainer
=================================
Language: Python 3.9 or newer
No AI API or extra Python packages needed.

HOW TO RUN ON WINDOWS
1. Install Python from python.org and check 'Add Python to PATH'.
2. Extract this ZIP to a folder.
3. Open Command Prompt in that folder.
4. Run: python main.py
   If this does not work, try: py main.py

HOW TO TEST
- Valid example:
  age = 20
  if age >= 18:
      print("Adult")

- Missing colon:
  if age >= 18
      print("Adult")

- Missing indentation:
  if True:
  print("Hello")

PROJECT LIMITATIONS
- Only Python code is supported.
- Performs tokenization and Python syntax checking; does not execute code.
- Does not detect runtime errors or all logical errors.
- Tokenization includes only non-whitespace, non-comment lexical tokens.
