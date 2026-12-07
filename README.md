# Random Password Generator (Python)

A simple and secure random password generator built using Python. It allows users to generate passwords of their desired length by selecting different character types.

## Features
- Custom password length (1–128 characters)
- Uppercase letters (A–Z)
- Lowercase letters (a–z)
- Numbers (0–9)
- Special characters (!@#$%^&*)
- Ensures at least one character from each selected category
- Input validation and error handling
- Secure random generation using Python's `secrets` module

## Technologies Used
- Python 3.14
- `secrets` module
- `string` module
- `sys` module

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/trisha-coded/Random-Password-Generator.git
   ```
2. Navigate to the project folder:
   ```bash
   cd Random-Password-Generator
   ```
3. Run the program:
   ```bash
   python password_generator.py
   ```

## Demo

![Random Password Generator Demo](password-generator-demo.png)

## Example Output
```text
Enter password length: 12
Include uppercase letters? (yes/no): yes
Include lowercase letters? (yes/no): yes
Include numbers? (yes/no): yes
Include special characters? (yes/no): yes

Generated Password: [Generated Password]
```

## Author
Trisha Chawla
