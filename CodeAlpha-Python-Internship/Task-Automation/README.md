# 📁 File Organizer — Python

A simple **file organization automation tool** developed in Python as part of my **CodeAlpha Python Programming Internship**.

## 📌 Project Overview

This project is a Python-based **File Organizer** that automatically organizes files into separate folders according to their file types.

The program scans a selected folder, identifies files based on their extensions, and moves them into appropriate categories such as **Images, Documents, Audio, Videos, and Others**.

This helps keep folders clean, organized, and easier to manage.

## ✨ Features

- 📂 Automatically organizes files
- 🖼️ Separates image files
- 📄 Separates document files
- 🎵 Separates audio files
- 🎬 Separates video files
- 📦 Moves unknown file types into an Others folder
- 🔄 Automatically creates required folders
- ⚡ Fast and simple file organization
- 🐍 Beginner-friendly Python implementation
- ✅ Displays the files that have been moved
- 🎯 Reduces manual file management

## 🗂️ Folder Structure

The program organizes files into the following categories:

```text
Test_Files/
│
├── Images/
│   ├── photo1.png
│   ├── photo2.png
│   ├── photo3.png
│   └── photo4.png
│
├── Documents/
│
├── Audio/
│
├── Videos/
│
└── Others/

🛠️ Technologies Used
Python 3
OS Module
File Handling
VS Code
Git & GitHub

▶️ How to Run
1. Clone the repository
git clone https://github.com/yashmadaan23/CodeAlpha_Task_Automation.git
2. Open the project folder
cd CodeAlpha_Task_Automation
3. Run the program
python file_organizer.py

⚙️ How It Works
The program scans the selected folder.
It checks the extension of each file.
The file type is identified.
The required category folder is created automatically if it does not exist.
The file is moved into the appropriate folder.
The program displays a confirmation message after organization is completed.

Example
If the folder contains:

photo1.png
photo2.png
document.pdf
song.mp3
video.mp4

The program organizes them as:

Images/
├── photo1.png
└── photo2.png

Documents/
└── document.pdf

Audio/
└── song.mp3

Videos/
└── video.mp4

📷 Example Output
Moved: photo1.png → Images
Moved: photo2.png → Images
Moved: document.pdf → Documents
Moved: song.mp3 → Audio
Moved: video.mp4 → Videos

✅ File organization completed successfully!
📚 Learning Outcomes

Through this project, I practiced:

Python variables and data types
Conditional statements
Loops
File handling
Working with file extensions
Using the os module
Directory creation and management
Automating repetitive tasks
Git and GitHub version control

💼 Internship
This project was completed as part of my Python Programming Internship at CodeAlpha.

👨‍💻 Author
Yash Madaan

GitHub: https://github.com/yashmadaan23
LinkedIn: https://www.linkedin.com/in/yash-madaan-a33344417/
