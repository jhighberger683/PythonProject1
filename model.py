import csv
import os


class VotingModel:
    def __init__(self, filename="data.csv"):
        self.filename = filename

        if not os.path.exists(self.filename):
            with open(self.filename, "w") as csvfile:
                pass
            #creates csv if not already existing



    def check_id(self, user_id)->bool:
        #looks for id to prevent voter fraud

        with open(self.filename, "r", newline='') as csvfile:
            reader = csv.reader(csvfile)
            #return any(row and row[0] == user_id for row in reader)
            for row in reader:
                if int(row[0]) == user_id:
                    return True
                else:
                    pass
            return False

    def log_vote(self, user_id, candidate)->None:
        #updates csv with vote and voter
        with open(self.filename, "a", newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow([user_id, candidate])