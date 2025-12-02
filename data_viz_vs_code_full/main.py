from src import generating_data, downloading_data, working_with_apis


def main():
  while True:
    print("\n=== DATA VISUALIZATION PROJECT ===")
    print("1. Chương 15 - Generating Data")
    print("2. Chương 16 - Downloading Data")
    print("3. Chương 17 - Working with APIs")
    print("0. Thoát")
    choice = input("Chọn (0-3): ").strip()

    if choice == "1":
      generating_data.run_demo()
    elif choice == "2":
      downloading_data.run_demo()
    elif choice == "3":
      working_with_apis.run_demo()
    elif choice == "0":
      print("Thoát chương trình.")
      break
    else:
      print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
  main()
