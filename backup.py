import shutil
import datetime
import os
# define a function => def
def  backup_file(source,destination):
    today = datetime.datetime.today().strftime("%Y-%M-%d_%H-%M-%S")
    backup_file_path =  os.path.join(destination,f"backup_{today}")
    shutil.make_archive(backup_file_path,"gztar",source)


source = r"d:\Python for devops"
destination = r"d:\Python for devops\backups"
backup_file(source,destination)