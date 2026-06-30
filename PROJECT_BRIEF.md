# Project Brief: Accessibility Color Contrast Checker

## Topic

The topic of this project is **accessibility** in digital design. Accessibility matters because websites, applications, dashboards, and digital documents are not useful if some users cannot read or interact with them. One common accessibility issue is poor color contrast. For example, light gray text on a white background may look modern, but it can be difficult or impossible to read for users with low vision, color vision differences, eye strain, or older screens.

## Artifact

The artifact is a small Python command-line tool called **Accessibility Color Contrast Checker**. The user enters a foreground color and a background color in hexadecimal format, or provides a CSV file with multiple color pairs. The tool calculates the contrast ratio for each pair and reports whether the pair passes accessibility standards for normal text, large text, and a stricter high-accessibility level.

The project stays intentionally simple. It does not try to replace a full design system or professional accessibility audit. Instead, it demonstrates how a technical tool can turn a social problem into something measurable and testable. A developer, student, or designer can run the script and immediately see which color choices may create barriers.

## Technical Concepts from the Course

This project connects several technical concepts from the course. First, it uses **Python programming** through functions, variables, conditionals, input validation, command-line arguments, and formatted output. Second, it uses **logic and decision rules** because the program classifies each result as pass or fail depending on specific contrast thresholds. Third, it uses **data concepts** by allowing the user to load a CSV file and evaluate multiple color pairs at once. Finally, it uses basic computational thinking because the problem is broken into smaller steps: validate color input, convert hexadecimal colors to RGB values, calculate luminance, calculate contrast ratio, and classify the result.

## Social Question

The social question this project engages is: **Who is included or excluded by everyday design choices?** Many accessibility problems are not caused by advanced technology failures. They are caused by small decisions, such as choosing colors that look stylish but are hard to read. This project shows that accessibility is not only an ethical issue but also a technical responsibility. By checking contrast before publishing a design, developers can reduce barriers and make digital spaces more usable for a wider range of people.

## Conclusion

The Accessibility Color Contrast Checker demonstrates the connection between computing and social impact. It uses a small amount of code to address a real accessibility issue. The main lesson is that technical choices are never neutral. Even a color decision can affect whether people can fully participate in digital life.
