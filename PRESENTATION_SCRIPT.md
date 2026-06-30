# Five-Minute Presentation Script

Hello everyone. For my integration project, I chose the topic of accessibility. My artifact is a Python tool called the Accessibility Color Contrast Checker. The goal of this project is to show how a simple technical tool can help identify a real social problem in digital design.

The problem I focused on is color contrast. Many websites and apps use colors that may look modern or visually appealing, but they are difficult for some users to read. For example, light gray text on a white background can be hard to see for people with low vision, color vision differences, eye strain, or older devices. This means that a design choice can become an accessibility barrier.

My artifact checks whether a foreground text color and a background color have enough contrast. The user can run the program in two ways. First, they can check one pair of colors directly from the command line. Second, they can provide a CSV file with several color combinations. The program then prints a table showing the contrast ratio and whether each pair passes or fails for normal text, large text, and a stricter accessibility level.

Technically, this project connects to several course concepts. It uses Python functions, variables, conditionals, command-line arguments, and error handling. It also uses logic because the program makes pass-or-fail decisions based on numerical thresholds. It uses data concepts because the program can read multiple rows from a CSV file and analyze them automatically. The process is also an example of computational thinking because the larger problem is broken into steps: validate the color, convert the hex value into RGB, calculate luminance, calculate the contrast ratio, and classify the result.

Here is how the artifact runs. After cloning the GitHub repository, the user can open the folder and run `python3 contrast_checker.py --csv sample_colors.csv`. The program reads the sample file and prints the result for each color pair. In the output, the user should pay attention to the column called `normal_text_AA`. If that column says fail, the color pair should not be used for regular text. For example, black text on white passes with a very high contrast ratio, but light gray text on white fails because the contrast is too low.

The social question behind the project is: who is included or excluded by everyday design choices? Accessibility is sometimes treated like an extra feature, but this project shows that it should be part of the development process. A small technical check can help prevent a website or application from excluding users.

In conclusion, this project demonstrates how computing connects with social responsibility. The artifact is simple, but the issue is important. Color decisions are technical decisions, and they can affect whether people can fully access information online.
