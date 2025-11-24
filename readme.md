# PASSWORD MANAGER

It is a project i took as a challenge to practice using json with python. It contains loading and changing json file, showing it in correct form and adding new content. It saves password in basic encrypted format. you can run it yourself or see IMG.

## Screenshot
<p align="center">
<img src="img/1.png" width="45%">
<img src="img/2.png" width="45%">
</p>

## Table Of Contents
- [Overview](#overview)
- [Features](#features)
- [My Process](#my-process)
  - [Library Used](#library-used)
  - [What I Learned](#what-i-learned)
  - [Working Design](#working-design)
- [How To Run](#how-to-run)
- [Author](#author)



## Overview
This is a simple command-line Password manager, where you get basic menu asking what operation to do, and depending on your choice it works on json file.

# Features
- Uses file handling so data is saved outside the code in json file.
- Asks user what to do and depending on that password is created, updated, destroyed or searched.
- It can Create, read, update and delete the data.
- It also gives out table for searched password containing service, username and password.
- It can override previous data to update it, if required even delete it.
- It can also give out total password saved and table of all the services.
- If json file is corrupted or empty it starts to work with an empty json.
- Uses Command-line so is cross platformed.

## My Process

This project is a fun project i took to practice json file handling with load and dump. I worked to create data, read date, update data and delete data all directly in json. I also learned how to encrypt and decrypt with the help of XOR fucntion.

### Library Used

- **Python 3**: The core programming language used is Python 3.
- **'Colorama'**: This is a third party library which i used to add colored text directly in CLI to make it much more attractive.

### What I Learned

I learned multiple things during this project, major ones are:
- Working with json and how to load and dump data.
- Handling error from json if file corrupted.
- Encryption and decryption via XOR.

### Working Design
The working Design and calling of each file is:
1. You run 'main' file and it takes you to 'functions' file to ask for code.
2. You choose code it asks you for details via 'functions' only.
3. Now it takes you to 'manager', which in-turn calls 'json' file for load and dump.
4. The Manager class work thing around and gives it back to 'main'.
5. Main prints it into your Command-line.


## How To Run

1. Ensure You have python 3 and 'Colorama' library for colored CLI with "pip install colorama".(If you do not want to install Colorama just comment out line 3 to 14 from manager, top 7 lines from funciton and line 3-9 from main.)
2. Run the script directly in Command-line using "main.py".

## Author
- Github - [Vikash Upadhyay](https://github.com/VikashUpadhyay442)