import database as db


class UserInterface:
    def __init__(self):
        self.db = db.Database()
        self.db.start()
        
        self.running = True

    def run(self):
        while self.running:
            self.proccess_input(input())

    def proccess_input(self, inp):
        if inp == "exit":
            self.runnning = False
            return 0