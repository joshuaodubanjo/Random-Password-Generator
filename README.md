# Python Random Password Generator

## Description
This project is a Python script that generates random passwords based on a user-defined length[cite: 5]. It demonstrates two different approaches to building the pool of characters used for the password generation.

## Features
The script contains two distinct methods for generating passwords:
*   **Method 1 (String Library):** Utilizes the built-in `string` module to automatically pull uppercase and lowercase letters, digits (0-9), and punctuation symbols.
*   **Method 2 (Manual Definition):** Manually defines the strings for `letters`, `digits`, and `symbols` without relying on the external `string` library.

Both methods combine the character sets into a single list or string, and then randomly choose characters to build a password of the requested length.

## Usage
To use this script, run it in a Python environment. The script is interactive and will prompt you for input:

1. The program will ask: `Enter the desired password length:`.
2. Enter an integer representing how long you want your password to be.
3. The script will output your randomly generated password using the format: `Generated password: <your_password>`.