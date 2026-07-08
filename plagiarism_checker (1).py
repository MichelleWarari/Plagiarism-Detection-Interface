"""
Simple Plagiarism Detection Tool
=================================
A beginner-friendly GUI application that compares two texts and reports
how similar they are, using two different similarity algorithms:

    1. Cosine Similarity   - measures the angle between word-frequency vectors
    2. Jaccard Similarity  - measures overlap between sets of unique words

Requires only Python's built-in Tkinter library (no external installs needed).

How to run:
    python plagiarism_checker.py
"""

import tkinter as tk
from tkinter import font as tkfont
import re
import string
import math
from collections import Counter


# ----------------------------------------------------------------------
# TEXT PREPROCESSING
# ----------------------------------------------------------------------
def preprocess_text(text):
    """
    Clean up raw text before comparing it:
      - lowercase everything
      - remove punctuation
      - collapse extra whitespace
      - split into a list of words
    """
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()
    words = text.split()
    return words


# ----------------------------------------------------------------------
# SIMILARITY ALGORITHMS
# ----------------------------------------------------------------------
def cosine_similarity(words1, words2):
    """
    Cosine similarity between two texts, treating each text as a
    word-frequency vector. Returns a value between 0 and 1.

    This is a pure-Python implementation (no scikit-learn needed),
    so the project has zero external dependencies.
    """
    if not words1 or not words2:
        return 0.0

    counts1 = Counter(words1)
    counts2 = Counter(words2)

    # Build the shared vocabulary of both texts combined
    vocabulary = set(counts1.keys()) | set(counts2.keys())

    # Build frequency vectors over that shared vocabulary
    vector1 = [counts1.get(word, 0) for word in vocabulary]
    vector2 = [counts2.get(word, 0) for word in vocabulary]

    # Dot product of the two vectors
    dot_product = sum(v1 * v2 for v1, v2 in zip(vector1, vector2))

    # Magnitude (length) of each vector
    magnitude1 = math.sqrt(sum(v ** 2 for v in vector1))
    magnitude2 = math.sqrt(sum(v ** 2 for v in vector2))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0

    return dot_product / (magnitude1 * magnitude2)


def jaccard_similarity(words1, words2):
    """
    Jaccard similarity = size of intersection / size of union
    of the two sets of unique words. Returns a value between 0 and 1.
    """
    set1 = set(words1)
    set2 = set(words2)

    if not set1 and not set2:
        return 0.0

    intersection = set1 & set2
    union = set1 | set2

    return len(intersection) / len(union)


# ----------------------------------------------------------------------
# GUI APPLICATION
# ----------------------------------------------------------------------
class PlagiarismCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Plagiarism Checker")
        self.root.geometry("900x700")
        self.root.minsize(700, 600)  # prevents the window from being shrunk too far
        self.root.configure(bg="#f4f6f8")

        self.header_font = tkfont.Font(family="Helvetica", size=18, weight="bold")
        self.label_font = tkfont.Font(family="Helvetica", size=11, weight="bold")
        self.result_font = tkfont.Font(family="Helvetica", size=13, weight="bold")

        self._build_layout()

    # ------------------------------------------------------------------
    def _build_layout(self):
        # Use grid on the root window so we can reserve fixed space for the
        # button and results section, and only let the text boxes stretch.
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)  # only the text-box row expands

        # ---- Title (row 0, fixed height) ----
        title_label = tk.Label(
            self.root,
            text="🔍 Plagiarism Detection Tool",
            font=self.header_font,
            bg="#f4f6f8",
            fg="#2c3e50",
        )
        title_label.grid(row=0, column=0, pady=(15, 5))

        # ---- Container for the two text boxes, side by side (row 1, expands) ----
        text_frame = tk.Frame(self.root, bg="#f4f6f8")
        text_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        text_frame.columnconfigure(0, weight=1)
        text_frame.columnconfigure(1, weight=1)
        text_frame.rowconfigure(1, weight=1)

        # --- Text Input 1 ---
        label1 = tk.Label(
            text_frame, text="Text 1", font=self.label_font, bg="#f4f6f8", fg="#34495e"
        )
        label1.grid(row=0, column=0, sticky="w", pady=(0, 5))

        self.text1 = tk.Text(
            text_frame, wrap="word", font=("Helvetica", 11),
            bd=1, relief="solid", padx=8, pady=8
        )
        self.text1.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        # --- Text Input 2 ---
        label2 = tk.Label(
            text_frame, text="Text 2", font=self.label_font, bg="#f4f6f8", fg="#34495e"
        )
        label2.grid(row=0, column=1, sticky="w", pady=(0, 5))

        self.text2 = tk.Text(
            text_frame, wrap="word", font=("Helvetica", 11),
            bd=1, relief="solid", padx=8, pady=8
        )
        self.text2.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        # ---- Check button (row 2, fixed height) ----
        check_button = tk.Button(
            self.root,
            text="Check Plagiarism",
            font=self.label_font,
            bg="#2980b9",
            fg="white",
            activebackground="#3498db",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.check_plagiarism,
        )
        check_button.grid(row=2, column=0, pady=15)

        # ---- Results section (row 3, fixed height reserved with minsize) ----
        self.root.rowconfigure(3, minsize=170)  # guarantees this row can't be squeezed away

        results_frame = tk.LabelFrame(
            self.root, text="Results", font=self.label_font,
            bg="#ffffff", fg="#2c3e50", padx=15, pady=15
        )
        results_frame.grid(row=3, column=0, padx=20, pady=(0, 20), sticky="nsew")
        results_frame.columnconfigure(0, weight=1)

        self.cosine_label = tk.Label(
            results_frame, text="Cosine Similarity: --",
            font=self.result_font, bg="#ffffff", fg="#2c3e50", anchor="w"
        )
        self.cosine_label.grid(row=0, column=0, sticky="ew", pady=4)

        self.jaccard_label = tk.Label(
            results_frame, text="Jaccard Similarity: --",
            font=self.result_font, bg="#ffffff", fg="#2c3e50", anchor="w"
        )
        self.jaccard_label.grid(row=1, column=0, sticky="ew", pady=4)

        self.status_label = tk.Label(
            results_frame, text="Status: --",
            font=self.result_font, bg="#ffffff", fg="#2c3e50", anchor="w",
            wraplength=800, justify="left"
        )
        self.status_label.grid(row=2, column=0, sticky="ew", pady=(10, 0))

    # ------------------------------------------------------------------
    def check_plagiarism(self):
        raw_text1 = self.text1.get("1.0", "end")
        raw_text2 = self.text2.get("1.0", "end")

        if not raw_text1.strip() or not raw_text2.strip():
            self.cosine_label.config(text="Cosine Similarity: --")
            self.jaccard_label.config(text="Jaccard Similarity: --")
            self.status_label.config(
                text="Status: Please enter text in both boxes.", fg="#c0392b"
            )
            return

        words1 = preprocess_text(raw_text1)
        words2 = preprocess_text(raw_text2)

        cosine_score = cosine_similarity(words1, words2)
        jaccard_score = jaccard_similarity(words1, words2)

        # Use the average of both scores to decide the overall match status
        average_score = (cosine_score + jaccard_score) / 2
        percentage = average_score * 100

        self.cosine_label.config(
            text=f"Cosine Similarity: {cosine_score * 100:.2f}%"
        )
        self.jaccard_label.config(
            text=f"Jaccard Similarity: {jaccard_score * 100:.2f}%"
        )

        if percentage >= 70:
            status_text = f"Status: Likely Plagiarism ({percentage:.2f}% average match)"
            status_color = "#c0392b"  # red
        elif percentage >= 40:
            status_text = f"Status: Possible Similarity ({percentage:.2f}% average match)"
            status_color = "#d35400"  # orange
        else:
            status_text = f"Status: Likely Original ({percentage:.2f}% average match)"
            status_color = "#27ae60"  # green

        self.status_label.config(text=status_text, fg=status_color)


# ----------------------------------------------------------------------
# ENTRY POINT
# ----------------------------------------------------------------------
def main():
    root = tk.Tk()
    app = PlagiarismCheckerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
