import sys
import os
import datetime

from zipfile import ZipFile
from PyQt6.QtWidgets import QFileDialog, QApplication

def make_reserve_arc(src, dest):
    print(f"Архивация папки {src}...")
    
    timestamp = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    zname = f"archive_{timestamp}.zip"
    zpath = os.path.join(dest, zname)
    
    with ZipFile(zpath, "w") as zfile:
        for root, dirs, files in os.walk(src):
            for file in files:
                if file == "archive.zip":
                    continue
                zfile.write(os.path.join(root, file), 
                        os.path.relpath(os.path.join(root, file), 
                                        os.path.join(src, '..')))
                
    print("Архивация прошла успешно, архив сохранен в папку назначения!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    print("Выберите папку для архивации")
    dialog = QFileDialog(None, "Выберите папку для архивации")
    dialog.setFileMode(QFileDialog.FileMode.Directory)
    src = dialog.getExistingDirectory()
    if not src:
        sys.exit()
        
    print("Выберите папку назначения для архивации")
    dialog = QFileDialog(None, "Выберите папку назначения для архивации")
    dialog.setFileMode(QFileDialog.FileMode.Directory)
    dest = dialog.getExistingDirectory()
    if not dest:
        sys.exit()

    make_reserve_arc(src, dest)
