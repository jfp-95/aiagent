from functions.get_files_info import *

from functions.run_python import *

def main():

    result = get_files_info({'directory': '.'})
    print(result)

    result = get_files_info({'directory': 'pkg'})
    print(result)


if __name__ == "__main__":
    main()
    