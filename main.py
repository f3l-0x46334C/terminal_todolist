import typing
from colorama import Fore, Back, Style
import os
import sys
import time

waittimer = 0.2
typingspeed = 0.002

def ttyper(text, speed):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(speed)
        
class todolistprogram:
    def __init__(self):
        self.base_path = os.path.dirname(os.path.abspath(__file__))
        self.todolistfile = os.path.join(self.base_path, "todolist.txt")
        
        print(Fore.GREEN + "\n ================= Terminal Todolist =================")
        time.sleep(0.1)
        print(Fore.GREEN + " =================" + Fore.WHITE + " Created by -- F3L " + Fore.GREEN + "=================\n" + Style.RESET_ALL)
        
        self.pause()
        time.sleep(waittimer)
        
        ttyper(Fore.GREEN + "\n -INITIALIZING DATA FILE..." + Style.RESET_ALL, 0.02)
                
        print("")
        if os.path.exists(self.todolistfile):
            print("  ## File Exists ##")
        else:
            with open(self.todolistfile , "w" , encoding="utf-8") as mainfile:
                mainfile.write("")
            print("  ## File Created! ##")
                
    def atask(self):
        while True:
            _temptask = input(Fore.WHITE + "\n ## Enter a task to add : " + Style.RESET_ALL)
            time.sleep(waittimer)
            ttyper(Fore.GREEN + "\n -SAVING..." + Style.RESET_ALL, 0.03)
            time.sleep(waittimer)

            with open(self.todolistfile , "a" , encoding="utf-8") as f:
                f.write(f" ○ {_temptask}" "\n")
            
            ttyper(Fore.GREEN + "\n -TASK SAVED ✓\n" + Style.RESET_ALL, 0.03)
            time.sleep(waittimer)
            
            addmorechoice = input(Fore.WHITE + "\n # Add more tasks? (Y/N) : " + Fore.GREEN)
            if addmorechoice.lower().strip() == "y":
                pass
            elif addmorechoice.lower().strip() == "n":
                print(Fore.GREEN + "\n # Returning to mainmenu... " + Style.RESET_ALL)
                time.sleep(waittimer)
                break
            else:
                self.error()
                time.sleep(waittimer)
                break

    def vtask(self):
        ttyper(Fore.GREEN + "\n -LOADING...\n" + Style.RESET_ALL, 0.05)
        time.sleep(waittimer)
        
        with open(self.todolistfile , "r" , encoding="utf-8") as f:
            _tempviewtask = f.read().strip()
            if _tempviewtask:
                print(Fore.GREEN + "\n ================= My To do list =================", Style.RESET_ALL)
                ttyper(" " + _tempviewtask, typingspeed)
                print(Fore.GREEN + "\n ================= My To do list =================", Style.RESET_ALL)
                print("\n")
            else:
                print(Fore.RED + "\n -NO DATA FOUND!" + Style.RESET_ALL)

                
        self.pause()
        time.sleep(waittimer)
    
    def dtask(self):
        ttyper(Fore.GREEN + "\n -LOADING...\n" + Style.RESET_ALL, 0.05)
        time.sleep(waittimer)
        
        with open(self.todolistfile , "r" , encoding="utf-8") as f:
            lines = f.readlines()
            tempviewtask = f.read().strip()
            
        print(Fore.GREEN + "\n ================= To-Do List =================" + Style.RESET_ALL)
        for i, line in enumerate(lines, start=1):
            ttyper(f"{i}. {line.strip()}",typingspeed+0.001)
            print("")
            print(Fore.GREEN + " -----------------------------------------------" + Style.RESET_ALL)
            
        dtaskchoice = input(Fore.RED + "\n ## Enter task number to remove : " + Style.RESET_ALL)

        if not dtaskchoice.isdigit():
            self.error()
            return
        index = int(dtaskchoice)

        if index < 1 or index > len(lines):
            self.error()
            return

        lines.pop(index - 1)

        with open(self.todolistfile, "w", encoding="utf-8") as f:
            f.writelines(lines)
        
        ttyper(Fore.GREEN + f"\n -TASK {dtaskchoice} REMOVED ✓\n" + Style.RESET_ALL, 0.03)
        print()
        
        self.pause()
        time.sleep(waittimer)      
            
    def ctask(self):
        while True:
            confirmation = input(Fore.RED + "\n # ARE YOU SURE? (Y/N) : " + Fore.RED)
            if confirmation.lower().strip() == "y":
                ttyper(Fore.GREEN + "\n -LOADING...\n" + Style.RESET_ALL, 0.05)
                time.sleep(waittimer)

                if os.path.getsize(self.todolistfile) == 0:
                    print(Fore.RED + "\n -YOU HAVE NO TASKS!\n" + Style.RESET_ALL)   
                    self.pause()
                    time.sleep(waittimer)
                else:
                    with open(self.todolistfile , "w" , encoding="utf-8") as f:
                        f.write("")
                    ttyper(Fore.GREEN + "\n -All TASKS REMOVED✓ \n\n" + Style.RESET_ALL, 0.05)
                    
                    self.pause()
                    time.sleep(waittimer)
                break
        
            elif confirmation.lower().strip() == "n":
                print(Fore.GREEN + "\n # Returning to mainmenu... " + Style.RESET_ALL)
                time.sleep(waittimer)
                break
            else:
                self.error()
                time.sleep(waittimer)
        
    
    def exitprogram(self):
        ttyper(Fore.MAGENTA + "\n Farewell\n\n" + Style.RESET_ALL, 0.05)
        time.sleep(1)
        sys.exit()
        
    def error(self):
        print(Fore.RED + "\a\n ### WRONG INPUT ### " + Style.RESET_ALL)
    
    def pause(self):
        input(Fore.WHITE + "  # Press enter key to continue.. # " + Style.RESET_ALL)
    
    def run(self):
        while True:
            time.sleep(0.5)
            print(Fore.GREEN + "\n =========================================")
            ttyper(Fore.GREEN + " ||" + Fore.WHITE + "   1. Add new task \n" + Style.RESET_ALL , typingspeed)
            print(Fore.GREEN + " || --------------------------------------")
            ttyper(Fore.GREEN + " ||" + Fore.WHITE + "   2. View all tasks \n" + Style.RESET_ALL , typingspeed)
            print(Fore.GREEN + " || --------------------------------------")
            ttyper(Fore.GREEN + " ||" + Fore.WHITE + "   3. Delete a task \n" + Style.RESET_ALL , typingspeed)
            print(Fore.GREEN + " || --------------------------------------")
            ttyper(Fore.GREEN + " ||" + Fore.WHITE + "   4. Remove all tasks \n" + Style.RESET_ALL , typingspeed)
            print(Fore.GREEN + " || --------------------------------------")
            ttyper(Fore.GREEN + " ||" + Fore.RED + "   5. Exit \n" + Style.RESET_ALL , typingspeed)
            print(Fore.GREEN + " =========================================\n")
            
            menuchoice = input(Fore.WHITE + " # Enter Menu Number : " + Fore.GREEN)

            if menuchoice == "1":
                self.atask()   
            elif menuchoice == "2":
                self.vtask()   
            elif menuchoice == "3":
                self.dtask()
            elif menuchoice == "4":
                self.ctask()
            elif menuchoice == "5":
                self.exitprogram()
            else:
                self.error()
                                
if __name__ == "__main__":
    app = todolistprogram()
    app.run()