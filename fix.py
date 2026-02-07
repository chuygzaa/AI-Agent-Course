import os
import shutil

# This deletes the accidental folders
# We use shutil.rmtree just in case the folder isn't empty
try:
    shutil.rmtree("calculator/lorem.txt")
    print("Deleted 'lorem.txt' directory.")
except FileNotFoundError:
    print("'lorem.txt' was already gone.")
except NotADirectoryError:
    print("'lorem.txt' is strictly a file (good!).")

try:
    shutil.rmtree("calculator/pkg/morelorem.txt")
    print("Deleted 'morelorem.txt' directory.")
except Exception as e:
    print(f"Status of morelorem: {e}")