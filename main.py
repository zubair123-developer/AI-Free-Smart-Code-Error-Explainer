"""AI-Free Smart Code Error Explainer — beginner-friendly compiler project."""
import ast
import io
import keyword
import tokenize
import tkinter as tk
from tkinter import ttk


def explain_error(error):
    """Return a friendly explanation of a Python SyntaxError."""
    message = error.msg.lower()
    if "expected ':'" in message:
        return "A colon (:) is missing. Add ':' after an if, for, while, def, or class header."
    if "was never closed" in message or "unexpected eof" in message:
        return "A bracket, parenthesis, or quote may not have been closed. Check matching pairs."
    if "unterminated string" in message:
        return "A string is missing its ending quotation mark."
    if "expected an indented block" in message:
        return "Python expects an indented line after a statement ending with ':'."
    if "cannot assign to" in message:
        return "The left side of '=' must be a variable or another valid assignment target."
    if "invalid syntax" in message:
        return "Python found code that does not follow its grammar. Check operators, punctuation, and nearby words."
    return "Check the structure of this statement and Python's syntax rules."


def analyze(source):
    """Return token lines and a syntax result. Does not execute user code."""
    token_lines = []
    try:
        for tok in tokenize.generate_tokens(io.StringIO(source).readline):
            if tok.type in (tokenize.ENCODING, tokenize.ENDMARKER, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT):
                continue
            if tok.type == tokenize.COMMENT:
                continue
            category = tokenize.tok_name[tok.type]
            if category == 'NAME':
                category = 'KEYWORD' if keyword.iskeyword(tok.string) else 'IDENTIFIER'
            elif category == 'OP':
                category = 'OPERATOR / DELIMITER'
            elif category == 'NUMBER':
                category = 'NUMBER'
            elif category == 'STRING':
                category = 'STRING'
            token_lines.append(f"Line {tok.start[0]:>2} | {tok.string!r:<16} | {category}")
    except (tokenize.TokenError, IndentationError) as error:
        token_lines.append(f"Tokenizer warning: {error}")

    try:
        ast.parse(source)
        result = "No syntax errors found. (This does not check runtime errors.)"
    except SyntaxError as error:
        result = (f"Syntax error on line {error.lineno}: {error.msg}\n\n"
                  f"Explanation: {explain_error(error)}")
    return token_lines, result


def main():
    window = tk.Tk()
    window.title('AI-Free Smart Code Error Explainer')
    window.geometry('930x700')
    window.minsize(720, 580)

    title = ttk.Label(window, text='AI-Free Smart Code Error Explainer', font=('Arial', 20, 'bold'))
    title.pack(pady=(16, 6))
    ttk.Label(window, text='Enter Python code. This tool analyzes code; it does not execute it.').pack()

    frame = ttk.Frame(window, padding=14)
    frame.pack(fill='both', expand=True)
    ttk.Label(frame, text='Python code:', font=('Arial', 12, 'bold')).pack(anchor='w')
    code_box = tk.Text(frame, height=9, font=('Consolas', 12), wrap='none')
    code_box.pack(fill='both', expand=True, pady=(4, 10))
    code_box.insert('1.0', 'age = 20\nif age >= 18:\n    print("Adult")\n')

    ttk.Label(frame, text='Tokens:', font=('Arial', 12, 'bold')).pack(anchor='w')
    token_box = tk.Text(frame, height=10, font=('Consolas', 10), wrap='none', state='disabled')
    token_box.pack(fill='both', expand=True, pady=(4, 10))
    ttk.Label(frame, text='Syntax check:', font=('Arial', 12, 'bold')).pack(anchor='w')
    result_box = tk.Text(frame, height=4, font=('Arial', 11), wrap='word', state='disabled')
    result_box.pack(fill='x', pady=(4, 10))

    def display(widget, text):
        widget.configure(state='normal')
        widget.delete('1.0', 'end')
        widget.insert('1.0', text)
        widget.configure(state='disabled')

    def on_analyze():
        tokens, outcome = analyze(code_box.get('1.0', 'end-1c'))
        display(token_box, '\n'.join(tokens) if tokens else '(No tokens)')
        display(result_box, outcome)

    ttk.Button(frame, text='Analyze Code', command=on_analyze).pack(anchor='e')
    on_analyze()
    window.mainloop()


if __name__ == '__main__':
    main()
