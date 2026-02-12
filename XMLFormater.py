import subprocess
import sys

def check_install(package):
    try:
        __import__(package)
    except ImportError:
        print(f"Le package '{package}' n'est pas installé. Installation...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

check_install("tkinter")
check_install("tqdm")
check_install('colorama')

from tkinter import *
from tkinter import filedialog
from tkinter import ttk
from tqdm import tqdm
from colorama import *
import os

init()

def FormaterScript():
    os.system('cls')

    win = Tk()
    win.title('XML TO HTML')
    print("Logs :\n")
    global directory
    directory = ""
    global file
    file = ""

    frm = ttk.Frame(win, padding=100)
    frm.grid()
    ttk.Label(frm, text="Veuillez sélectionez le fichier").grid(column=0, row=3)
    ttk.Label(frm, text="Sélectionnez un dossier de sauvegarde (default = dossier du script)").grid(column=0, row=0)
    ttk.Button(frm, text="Parcourir", command=save_file).grid(column=1, row=0)
    ttk.Button(frm, text="Insérer", command=insert_file).grid(column=1, row=3)
    ttk.Button(frm, text="Convertir", command=convert).grid(column=1, row=6)
    win.mainloop()

def insert_file():
    global file
    global filename
    global filestr
    global filecontent
    file = filedialog.askopenfile(title="Sélectionnez un fichier XML",
                                filetypes=[("Fichiers XML", "*.xml"), ("Tout les fichiers", "*.*")])
    filestr = str(file)
    filecontent = file.read()
    filename = os.path.basename(file.name)
    filename = os.path.splitext(filename)[0] + ".html"
    print("Selected file -->" + filestr)
def save_file():
    global directory
    directory = filedialog.askdirectory(title="Chemin de sauvegarde")
    print("Selected path --> " + directory)

def convert():
    if not file:
        print('Veuillez sélectionner un fichier')
        return

    else:
        with open(os.path.join(directory, filename), "w") as f:
            f.write("<pre>\n" + filecontent.replace("\n", "<br>") + "\n</pre>")
            for i in tqdm(range(10000000)):
                pass
            print('Fichier créé avec succès')

def AdditionScript():
    os.system('cls')

    win = Tk()
    win.title('XML Addition')
    print("Logs :\n")
    global filename
    filename = ""
    global files
    files = ""
    global directoryf
    directoryf = ""
    global filenamestr
    filenamestr = ""
    global content
    content = ""
    

    frm = ttk.Frame(win, padding=100)
    frm.grid()
    ttk.Label(frm, text="Veuillez sélectionnez les fichiers").grid(column=0, row=3)
    ttk.Button(frm, text='Insérer', command=insert_files).grid(column=1, row=3)
    ttk.Label(frm, text='Veuillez sélectionnez un dossier de sauvegarde').grid(column=0, row=0)
    ttk.Button(frm, text="Parcourir", command=save_directory).grid(column=1, row=0)
    buttonsave = Button(win, text='Sauvegarder avec ce nom', command=save_files)
    buttonsave.grid(column=0, row=6)
    filename = Entry(win)
    filename.grid(column=0, row=3)

    win.mainloop()

def insert_files():
    global files
    global content
    files = filedialog.askopenfilenames(title="Sélectionnez les fichiers XML",
                                       filetypes=[("Fichiers XML", "*.xml")])

    for file_path in files:
        filestr = str(file_path)
        print("Selected Files --> " + filestr)
        with open(file_path, 'r', encoding='utf-8') as singlefile:
            content += singlefile.read()

def save_directory():
    global directoryf
    directoryf = filedialog.askdirectory(title="Chemin de sauvegarde")
    print("Selected path --> " + directoryf)

def save_files():
    global filename
    global filenamestr

    filenamestr = filename.get().strip()

    if files == "":
        print('Veuillez sélcectionnez un fichier')
    else:
        if directoryf == "":
            print("Veuillez sélectionnez un chemin")
        else:
            if filenamestr == "":
                print('Veuillez sélectionnez un nom')
            else:
                filenamestr = os.path.splitext(filenamestr)[0] + '.xml'
                with open(os.path.join(directoryf, filenamestr), "w", encoding="utf-8") as file:
                    file.write(content)
                print('Fichier créé avec succès')

def FormaterScriptMulti():
    os.system('cls')

    win = Tk()
    win.title('XML TO HTML')
    print("Logs :\n")
    global directorymulti
    directorymulti = ""
    global filemulti
    filemulti = ""

    frm = ttk.Frame(win, padding=100)
    frm.grid()
    ttk.Label(frm, text="Veuillez sélectionez le fichier").grid(column=0, row=3)
    ttk.Label(frm, text="Sélectionnez un dossier de sauvegarde (default = dossier du script)").grid(column=0, row=0)
    ttk.Button(frm, text="Parcourir", command=save_filemulti).grid(column=1, row=0)
    ttk.Button(frm, text="Insérer", command=insert_filemulti).grid(column=1, row=3)
    ttk.Button(frm, text="Convertir", command=convertmulti).grid(column=1, row=6)
    win.mainloop()

def insert_filemulti():
    global filemulti
    global filestrmulti
    filemulti = filedialog.askopenfilenames(title="Sélectionnez un fichier XML",
                                filetypes=[("Fichiers XML", "*.xml"), ("Tout les fichiers", "*.*")])
    for file_path in filemulti:
        filestrmulti = str(file_path)
        print("Selected Files --> " + filestrmulti)

def save_filemulti():
    global directorymulti
    directorymulti = filedialog.askdirectory(title="Chemin de sauvegarde")
    print("Selected path --> " + directorymulti)

def convertmulti():
    if not filemulti:
        print('Veuillez sélectionner un fichier')
        return

    for file_path in filemulti:
        try:
            filenamemulti = os.path.splitext(os.path.basename(file_path))[0] + ".html"

            with open(file_path, "r", encoding="utf-8") as filemultiread:
                filecontentmulti = filemultiread.read()

            save_path = os.path.join(directorymulti if directorymulti else os.getcwd(), filenamemulti)

            with open(save_path, "w", encoding="utf-8") as singlefilemulti:
                singlefilemulti.write("<pre>\n" + filecontentmulti.replace("\n", "<br>") + "\n</pre>")

            print(Fore.GREEN + f"Success {file_path} --> {save_path}")
            print(Fore.WHITE + "")

        except Exception as e:
            print(Fore.RED + f"Erreur {file_path} : {e}")

def menu():
        answer = ""
        os.system('cls')
        print(f'''
         _   _ __   _____  ___ _     
        | | | |\ \ / /|  \/  || |    
        | |_| | \ V / | .  . || |    
        |  _  | /   \ | |\/| || |    
        | | | |/ /^\ \| |  | || |____
        \_| |_/\/   \/\_|  |_/\_____/
        Xml formater tool                                
        ''')
        print('1 : Formater un xml')
        print('2 : Combiner des xml en un seul fichier')
        print('3 : Formater plusieurs XML\n')
        answer = input('--> ')

        while True:
            if answer == '1':
                FormaterScript()
                menu()
            else:
                if answer == '2':
                    AdditionScript()
                    menu()
                else:
                    if answer == '3':
                        FormaterScriptMulti()
                        menu()
                    else:
                        print('Veuillez entrez un chiffre valide')
                        answer = input('--> ')
menu()