import os
# no comments because that just wastes your time, or does it? anyways all credits to divingwhale103 on github
choices = [
"1. find files by extension",
"2. find duplicate filenames",
"3. find duplicate files",
"4. exit",
"5. empty file detector",
"6. search files by name",
"7. search text inside files with your extension"
]
while True:
    for choice in choices:
        print(choice)
    user_choice = input("choice: ")
    if user_choice == "1":
        files_found = []
        ext = input("your extension: (example: py, bat, cpp, c, js, txt): ")
        print("scanning files...")
        files = [f for f in os.listdir(".") if os.path.isfile(f)]
        for file in files:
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
        filess = [f for f in os.listdir(".") if os.path.isfile(f)]
        for file in filess:
            if filess.count(file) > 1:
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
        files = [f for f in os.listdir(".") if os.path.isfile(f)]
        for file in files:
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
        print("scanning files...")
        files = [f for f in os.listdir(".") if os.path.isfile(f)]
        for file in files:
            with open(file, "r") as filee:
                files_content.append(filee.read())
        for content in files_content:
            if len(content) == 0:
                print(f"{files[a]} is empty")
            else:
                print(f"{files[a]} is not empty")
            a += 1
        print()
    elif user_choice == "6":
        user_search_input = input("search: ").lower()
        if user_search_input.strip() != "":
            print("scanning files...")
            files = [f for f in os.listdir(".") if os.path.isfile(f)]
            files_found = []
            for file in files:
                if user_search_input in file.lower():
                    files_found.append(file)
            if len(files_found) < 1:
                print("no files found... \n")
            else:
                print("files found:")
                for file in files_found:
                    print(file)
        else:
            print("you left the search input blank...\n")
        print()
    elif user_choice == "7":
        files_content = []
        files_found = []
        files_names = []
        new_files = []
        i = 0 # counter
        user_search_input = input("search: ").lower()
        ext = input("your extension (type none for no extension, only type the extension, no need for the dot): ").lower().strip()
        if user_search_input.strip() != "":
            print("scanning files...")
            files = [f for f in os.listdir(".") if os.path.isfile(f)]
            for file in files:
                if ext == "none":
                    if "." not in file:
                        new_files.append(file)
                elif file.endswith("." + ext):
                    new_files.append(file)
            files = new_files.copy()
            for file in files:
                files_names.append(file)
                with open(file, "r") as filee:
                    files_content.append(filee.read().lower())
            for content in files_content:
                if user_search_input in content:
                    files_found.append(files_names[i])
                i += 1
            if len(files_found) < 1:
                print("no files found...\n")
            else:
                print("files found: ")
                for file in files_found:
                    print(file)
            print()
        else:
            print("you typed a blank input")
    else:
        print("invalid choice...\n")