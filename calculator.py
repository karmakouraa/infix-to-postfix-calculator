import tkinter as tk
from tkinter import messagebox
from math import pow


class CheckParentheses:

    def balanced(self, exp):
        stack = []
        for ch in exp:
            if ch == '(':
                stack.append(ch)
            elif ch == ')':
                if not stack:
                    return "False"
                stack.pop()
        return len(stack) == 0


class InfixToPostfix:

    def priority(self, ch):
        if ch in ['+', '-']: return 1
        elif ch in ['*', '/']: return 2
        elif ch == '^': return 3
        return 0

    def inf_to_post(self, exp, steps=None):
        stack = []
        postfix = ""
        i = 0

        while i < len(exp):
            if exp[i] == ' ':
                i += 1
                continue

            if exp[i].isdigit():
                token = ""
                while i < len(exp) and exp[i].isdigit():
                    token += exp[i]
                    postfix += exp[i]
                    i += 1
                postfix += ' '
                if steps is not None:
                    steps.append((token, list(stack), postfix.strip(), "operand → append to postfix"))
                continue

            elif exp[i] == '(':
                stack.append(exp[i])
                if steps is not None:
                    steps.append(('(', list(stack), postfix.strip(), "push '(' to stack"))

            elif exp[i] == ')':
                while stack and stack[-1] != '(':
                    popped = stack.pop()
                    postfix += popped + ' '
                    if steps is not None:
                        steps.append((')', list(stack), postfix.strip(), f"pop '{popped}' to postfix"))
                stack.pop()
                if steps is not None:
                    steps.append((')', list(stack), postfix.strip(), "discard matching '('"))

            else:
                while (stack and
                       (self.priority(exp[i]) < self.priority(stack[-1]) or
                       (self.priority(exp[i]) == self.priority(stack[-1]) and exp[i] != '^'))):
                    popped = stack.pop()
                    postfix += popped + ' '
                    if steps is not None:
                        steps.append((exp[i], list(stack), postfix.strip(), f"higher/equal priority → pop '{popped}' to postfix"))
                stack.append(exp[i])
                if steps is not None:
                    steps.append((exp[i], list(stack), postfix.strip(), f"push '{exp[i]}' to stack"))

            i += 1

        while stack:
            popped = stack.pop()
            postfix += popped + ' '
            if steps is not None:
                steps.append(('end', list(stack), postfix.strip(), f"end of input → pop '{popped}' to postfix"))

        return postfix


class PostfixEvaluation:

    def calculate(self, num1, num2, op):
        if op == '+': return num1 + num2
        elif op == '-': return num1 - num2
        elif op == '*': return num1 * num2
        elif op == '/': return 0 if num2 == 0 else num1 / num2
        elif op == '^': return pow(num1, num2)
        return 0

    def postfix_evaluate(self, exp, steps=None):
        stack = []
        for token in exp.split():
            if token.isdigit():
                stack.append(float(token))
                if steps is not None:
                    steps.append((token, list(stack), f"push {token}"))
            else:
                num2, num1 = stack.pop(), stack.pop()
                result = self.calculate(num1, num2, token)
                stack.append(result)
                if steps is not None:
                    steps.append((token, list(stack), f"{num1} {token} {num2} = {result}"))
        return stack[-1]


checker = CheckParentheses()
converter = InfixToPostfix()
evaluator = PostfixEvaluation()


def calculate_expression():
        expression = entry.get()

        if not expression:
            result_label = "Result: $  "
            return
        conv_steps, eval_steps = [], []
        postfix = converter.inf_to_post(expression, conv_steps)
        result  = evaluator.postfix_evaluate(postfix, eval_steps)

        postfix_label.config(text="Postfix:  " + postfix.strip())
        result_label.config(text="Result:   " + str(result))

        steps_box.config(state="normal")
        steps_box.delete("1.0", "end")

        steps_box.insert("end", "── Conversion ──\n", "header")
        for token, stack, output, action in conv_steps:
            steps_box.insert("end", f"  token   {token}\n")
            steps_box.insert("end", f"  stack   [ {' | '.join(stack)} ]\n")
            steps_box.insert("end", f"  postfix {output}\n")
            steps_box.insert("end", f"  action  {action}\n")
            steps_box.insert("end", "  " + "─" * 46 + "\n", "sep")

        steps_box.insert("end", "\n── Evaluation ──\n", "header")
        for token, stack, action in eval_steps:
            steps_box.insert("end", f"  token  {token}\n")
            steps_box.insert("end", f"  stack  [ {' | '.join(str(v) for v in stack)} ]\n")
            steps_box.insert("end", f"  action {action}\n")
            steps_box.insert("end", "  " + "─" * 46 + "\n", "sep")

        steps_box.config(state="disabled")


        
root = tk.Tk()
root.title("Infix To Postfix Calculator")

tk.Label(root, text="Infix To Postfix Calculator", font=("Arial", 18, "bold")).pack(pady=10)

entry = tk.Entry(root, font=("Arial", 16), width=32)
entry.pack(pady=6)

tk.Button(root, text="Calculate", font=("Arial", 14), command=calculate_expression).pack(pady=6)

postfix_label = tk.Label(root, text="Postfix:  ", font=("Courier", 13), anchor="w")
postfix_label.pack(fill="x", padx=20)

result_label = tk.Label(root, text="Result:   ", font=("Courier", 13, "bold"), anchor="w")
result_label.pack(fill="x", padx=20, pady=(0, 8))

frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")

steps_box = tk.Text(frame, font=("Courier", 11), state="disabled",
                    yscrollcommand=scrollbar.set, relief="flat",
                    bg="#f5f5f5", fg="#222222", padx=8, pady=6)
steps_box.pack(fill="both", expand=True)
scrollbar.config(command=steps_box.yview)

steps_box.tag_config("header", font=("Courier", 11, "bold"), foreground="#444444")
steps_box.tag_config("sep", foreground="#bbbbbb")

root.mainloop()