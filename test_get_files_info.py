from functions.get_files_info import get_files_info

print("1. Testing 'calculator' folder:")
print(get_files_info("calculator", "."))

print("\n------------------------------------------------")
print("2. Testing 'pkg' folder:")
print(get_files_info("calculator", "pkg"))

print("\n------------------------------------------------")
print("3. Testing invalid '/bin' path:")
print(get_files_info("calculator", "/bin"))

print("\n------------------------------------------------")
print("4. Testing invalid '../' path:")
print(get_files_info("calculator", "../"))