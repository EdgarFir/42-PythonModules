import sys

def main():
    print("=== Command quest ===")
    argc = len(sys.argv)

    if argc - 1 == 0:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {argc - 1}")
    for i in range(argc - 1):
        print(f"Argument {i + 1}: {sys.argv[i + 1]}")
    print(f"Total arguments: {argc}")
    
if __name__ == "__main__":
    main()