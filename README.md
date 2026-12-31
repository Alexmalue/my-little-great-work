# My Little Great Work

Small tools, built in public, at the intersection of financial mathematics, education, and artificial intelligence.

I am Alex Malue Machado, a mathematics teacher and pedagogical coordinator in Rio Grande do Sul, Brazil. This repository collects my early work in Python and AI, one useful project at a time. Each project starts from a real problem I meet in the classroom, in my writing on financial education, or in my own investments, and ends as something people can actually use.

The rule of this repository is simple, I only publish code that I can explain in my own words. AI helps me move faster with interfaces, tests, and repetitive parts. The problem, the core logic, the numbers, and the final decision are mine.

## Projects

| Project | What it does | What I practiced |
| --- | --- | --- |
| [Hidden fee calculator, Python](first_calculator.py) | Finds the hidden monthly interest rate in an installment purchase and compares it with the return on money kept invested, to decide between paying upfront or in installments. | Functions, conditionals, user input, and a bisection search for the rate. |
| [Hidden fee calculator, web version](first_calculator.html) | The same calculator as a small web page, published for readers of my financial education blog. | HTML forms, CSS, JavaScript, input validation, and number formatting. |
| [Real value of money calculator](second_calculator.html) | Shows the nominal value of an investment, its real value after inflation, and the real gain over a number of months. | Loops, compound growth, inflation adjustment, and Brazilian currency formatting. |
| [Money jars, Python](little_boxes.py) | Splits monthly income into the six jars from *Secrets of the Millionaire Mind*, 50% for basic needs and 10% each for financial freedom, long term savings, education, fun, and giving. | Variables, percentages, user input, and money formatting. |
| [Money jars, web version](caixinhas.html) | The same jar system as a small web page, with Brazilian currency formatting. | HTML forms, CSS, JavaScript functions, and debugging scope and method names. |
| [My Task List](task_list.html) | A simple task list that adds, completes, and deletes tasks, saving them in the browser so they are still there when the page is reopened. | DOM rendering, events, arrays of objects, and localStorage with JSON. |

## How to run

For the Python calculator, with Python 3 installed:

```bash
python first_calculator.py
```

The program asks for the upfront price, the installment value, the number of installments, and the monthly return on money kept invested. It prints the hidden rate and a recommendation.

For the money jars in Python:

```bash
python little_boxes.py
```

The program asks for your monthly income and prints how much goes into each jar.

For the web tools, open `first_calculator.html`, `second_calculator.html`, `caixinhas.html`, or `task_list.html` in any browser. No installation is needed.

## Learning path

Python is the center of my current route, backend, data, automation, and AI, with Git and GitHub in daily use, SQL only as projects require it, and TypeScript later, when a project needs a richer frontend. I study fundamentals in short sessions and apply each new idea in a project in the same week.

## Roadmap

- [x] Money jars calculator, based on the jar system from *Secrets of the Millionaire Mind*
- [ ] A small monitor for three long term stocks, price, average cost, dividends, and yield on cost
- [ ] A reader that turns receipts or expenses into a spreadsheet summary
- [ ] A script and carousel generator for financial education content, with human review before publishing
- [ ] A chat with my financial mathematics booklet, answering with the source page

## About

I write about financial mathematics in plain language, and I am building useful tools in public, one step at a time, on the blog [Finanças com Alex M. Machado](https://financascomalexmachado.blogspot.com/).

*Em português, este repositório guarda meus primeiros projetos em Python e IA, ferramentas pequenas de matemática financeira, construídas em público, uma de cada vez.*
