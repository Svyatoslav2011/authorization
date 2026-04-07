import os
from cryptography.fernet import Fernet

def write_key():
    if not os.path.exists("key.key"):
        key = Fernet.generate_key()
        with open("key.key", "wb") as key_file:
            key_file.write(key)
        with open("key.key", "rb") as key_file:
            key = key_file.read()
        return key

def load_key():
    with open("key.key", "rb") as key_file:
            return key_file.read()

def add():
     login = input("Введите логин:")
     password = input("Введите пароль:")
     key = load_key()
     f = Fernet(key)
     encrypted_password = f.encrypt(password.encode()).decode()
     with open("passwords.txt", "a") as file:
          file.write(f"{login}|{encrypted_password}\n")

def view():
     key = load_key()
     f = Fernet(key)
     with open("passwords.txt", "r") as file:
         lines = file.readlines()
     for line in lines:
         line = line.strip()
         login, encrypted_password = line.split("|")
         decrypted_password = f.decrypt(encrypted_password.encode()).decode()
         print(f"Логин: {login} | Пароль: {decrypted_password}")

def main():
     write_key()
     while True:
         choice = input("Хотите добавить новый пароль или посмотреть уже существующие?\n1. Посмотреть\n2. Добавить\n3. Выйти\nВведите номер действия: ")
         if choice == "1":
              view()
         elif choice == "2":
              add()
         elif choice == "3":
              print("До свидания!")
              break
         else:
              print("Неверный ввод. Пожалуйста, выберете 1, 2 или 3")
        
if __name__ == "__main__":
    main()