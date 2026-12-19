import os
choices = [
"1. find files by extension",
"2. find duplicate filenames",
"3. find duplicate files",
"4. exit",
"5. empty file detector"
]
while True:
    for choice in choices:
        print(choice)
    user_choice = input("choice: ")
    if user_choice == "1":
        files_found = []
        ext = input("your extension: (example: py, bat, cpp, c, js, txt): ")
        print("scanning files...")
        for file in os.listdir("."):
            if file.endswith(f".{ext}"):
                files_found.append(file)
        if len(files_found) < 1:
            print(f"no files found with the extension: {ext}..\n")
        else:
            print("files found:")
            for file in files_found:
                print(file)
            print()
    elif user_choice == "2":
        files = []
        print("scanning files...")
        for file in os.listdir("."):
            if os.listdir(".").count(file) > 1:
                files.append(file)
        if len(files) < 1:
            print(f"no duplicate filenames found...\n")
        else:
            print("duplicate filenames found:")
            for file in files:
                print(file)
            print()
    elif user_choice == "3":
        files_content = []
        files_names = []
        print("scanning files and their contents...")
        for file in os.listdir("."):
            with open(file, "r") as filee:
                files_content.append(filee.read())
                files_names.append(file)
        i = 0
        for file_content in files_content:
            if files_content.count(file_content) > 1:
                print(f"{files_names[i]}: duplicate found")
            else:
                print(f"{files_names[i]}: safe")
            i += 1
        print()
    elif user_choice == "4":
        break
    elif user_choice == "5":
        a = 0
        files_content = []
        files_names = []
        print("scanning files...")
        dirs_and_files = os.listdir(".")
        if ".git" in dirs_and_files:
            dirs_and_files.remove(".git")
        for file in dirs_and_files:
            with open(file, "r") as filee:
                files_content.append(filee.read())
                files_names.append(file)
        for content in files_content:
            if len(content) == 0:
                print(f"{files_names[a]} is empty")
            else:
                print(f"{files_names[a]} is not empty")
        a += 1
    else:
        print("invalid choice...\n")

