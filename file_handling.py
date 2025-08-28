def read_write_file():
    filename = input("Enter the filename to modify: ").strip()
    message = "Welcome Have a nice Day, Remember you are too blessed to be stressed!\n"

    try:
        with open(filename, 'r') as file:  
            contents = file.read()
        
        # modified = contents.append(message)

        with open(filename,'w') as new_file:
            new_file.write(message)

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

read_write_file()
