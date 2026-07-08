# Simple Plagiarism Checker

A beginner-friendly desktop app that compares two pieces of text and tells you how similar they are. Built with Python's built-in **Tkinter** GUI library — no external dependencies required.

## Features

-  Two text boxes for pasting the texts you want to compare
-  Two similarity algorithms, implemented from scratch:
  - **Cosine Similarity** — compares word-frequency vectors
  - **Jaccard Similarity** — compares sets of unique words
-  Basic text preprocessing (lowercasing, punctuation removal, whitespace cleanup)
-  Color-coded result status:
  - 🔴 **Likely Plagiarism** — 70%+ average similarity
  - 🟠 **Possible Similarity** — 40–70% average similarity
  - 🟢 **Likely Original** — below 40% average similarity

## Screenshot

*(Add a screenshot of the app here once you run it — drag an image into this section on GitHub or reference it like below)*
<img width="960" height="504" alt="PlagiarismChecker1" src="https://github.com/user-attachments/assets/d9ed231e-2415-4005-866d-6b3a9c23f45f" />
<img width="960" height="504" alt="PlagiarismChecker3" src="https://github.com/user-attachments/assets/7b88e2ab-9abf-4593-9656-811d2064d5a6" />
<img width="960" height="504" alt="PlagiarismChecker2" src="https://github.com/user-attachments/assets/180cbc2e-2d1b-4d23-b4c4-f145f92d78cb" />

```
![App screenshot](screenshot.png)
```

## Requirements

- Python 3.7+
- No pip installs needed — only uses Python's standard library (`tkinter`, `re`, `string`, `math`, `collections`)

> **Note:** On some Linux distributions, Tkinter isn't installed by default alongside Python. If you get a `ModuleNotFoundError: No module named 'tkinter'`, install it with:
> ```bash
> sudo apt-get install python3-tk
> ```

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/plagiarism-checker.git
   cd plagiarism-checker
   ```
2. Run the app:
   ```bash
   python plagiarism_checker.py
   ```
3. Paste your two texts into the boxes, click **Check Plagiarism**, and view the results.

## How It Works

1. **Preprocessing** (`preprocess_text`): lowercases text, strips punctuation, and splits it into a list of words.
2. **Cosine Similarity** (`cosine_similarity`): builds a word-frequency vector for each text over their shared vocabulary, then calculates the cosine of the angle between the two vectors. A score of 1.0 means identical word usage patterns; 0.0 means no overlap.
3. **Jaccard Similarity** (`jaccard_similarity`): treats each text as a set of unique words and calculates the size of the intersection divided by the size of the union.
4. The app averages both scores to decide the overall match status shown in the Results section.

## Project Structure

```
plagiarism-checker/
├── plagiarism_checker.py   # Main application (GUI + algorithms)
└── README.md               # This file
```

## Possible Improvements

- Swap the custom cosine similarity with scikit-learn's `TfidfVectorizer` for a more advanced, real-world approach
- Add file upload support (.txt, .docx) instead of only copy-paste
- Highlight the specific overlapping words/phrases between the two texts
- Add a word/character count display next to each text box

## License

This project is free to use and modify for learning purposes.
