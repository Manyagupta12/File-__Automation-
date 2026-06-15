# File Automation using Python

import os
import shutil

print("\n 1. Create a File")
print("\n 2. Rename a File")
print("\n 3. Delete a File")
print("\n 4. Move a File")
print("\n 5. Make a Backup of a File")
print("\n 6. Make a Zip File")
print("\n 7. Unzip a File")
print("\n 8. Exit")

Choice = int(input("\n Enter your choice: "))

if Choice == 1:
    filename = input("\n Enter the name of the file : ")
    with open(filename, "w") as file:
        print("File created successfully")

elif Choice == 2:
     old_name = input("\n Enter the name of the file to be renamed :")
     new_name = input("\n Enter the new name of the file : ")

     os.rename(old_name, new_name)
     print("File renamed successfully")

elif Choice == 3:
    filename = input("\n Enter the file name to be deleted : ")     
    os.remove(filename)
    print("File deleted successfully")

elif Choice == 4:
    source = input("\n Enter the source file name : ")
    destination = input("\n Enter the destination of the file :")

    shutil.move(source, destination)
    print("File moved successfully")

elif Choice == 5: 
     source = input("\n Enter the source file name : ")
     backup = input("\n Enter the backup file name : ")
     
     for files in os.listdir(source):
         source_file = os.path.join(source, files)
         backup_file = os.path.join(backup, files)

         shutil.copy(source_file, backup_file)
     print("Backup created successfully")

elif Choice == 6:
    source = input("\n Enter the folder be zipped:")
    zip_file = input("\n Enter the name of the zip file:")

    shutil.make_archive(zip_file, "zip", source )

    
elif Choice == 7:
    zip_file =  input("\n Enter the name of the zip file to be unzipped : ")    
    destination = input("\n Enter the name of unzip folder : ")

    shutil.unpack_archive(zip_file, destination)

elif Choice == 8:
    print("\n Exiting the program")
    exit()

else:
    print("\n Invalid choice. Please try again.")    