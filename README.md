# Trigonometric Ceva Solver

A Python-based numerical solver designed to calculate unknown angles in **Trigonometric Ceva's Theorem** problems. This tool is particularly useful for competitive math (Olympiads) and advanced geometry verification.

## 📌 Overview

In geometry, the trigonometric form of Ceva's Theorem states that for a triangle $ABC$ and a point $P$, the following holds:

$$\frac{\sin(\angle ABD)}{\sin(\angle DBC)} \cdot \frac{\sin(\angle BCE)}{\sin(\angle ECA)} \cdot \frac{\sin(\angle CAF)}{\sin(\angle FAB)} = 1$$

This script solves for an unknown angle $x$ when the equation is formatted as:
$$\frac{\sin(ax + b)}{\sin(cx + d)} = \frac{\sin(e) \cdot \sin(f)}{\sin(g) \cdot \sin(h)}$$

## 🚀 Features

* **Precision:** Uses `SymPy` for symbolic computation and high-precision root finding.
* **Robustness:** Employs a hybrid approach (Numpy scanning + `nsolve`) to ensure no roots are missed in the $[0, 180]$ range.
* **Safety:** Automatically filters out "false roots" where the denominator would be zero (singularities).

<img width="350" height="118" alt="image" src="https://github.com/user-attachments/assets/958c5754-7001-432f-a44c-cd61c6ad06ce" />

## 🛠 Installation

Ensure you have Python 3.8+ installed. You will need `numpy` and `sympy`.

```bash
pip install numpy sympy


