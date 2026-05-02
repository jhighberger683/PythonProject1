from VotingBallot import Ui_MainWindow
from PyQt6 import QtCore, QtGui, QtWidgets
from model import VotingModel

class Logic(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.model = VotingModel()
        #Setting up csv file

        self.ui.SubmitButton.clicked.connect(self.submit)


    def reset_ui(self)->None:
        self.ui.IDInput.clear()
        for radio in [self.ui.LeoVote, self.ui.MochiVote, self.ui.CherryVote]:

            radio.setAutoExclusive(False)
            radio.setChecked(False)
            radio.setAutoExclusive(True)
        #resets radios and clears text box


    def get_candidate(self)->str:
    #just a standard getter for vote status
        if self.ui.LeoVote.isChecked():
            return 'Leonardo'
        elif self.ui.MochiVote.isChecked():
            return 'Mochi'
        elif self.ui.CherryVote.isChecked():
            return 'Cherry'
        else:
            return None





    def submit(self)->None:
    #bulk of the "thinking" but mostly error handling
        user_id = self.ui.IDInput.text().strip()
        candidate = self.get_candidate()

        try:
            user_id = int(user_id)
            if user_id <= 0:
                raise ValueError
            if user_id == '':
                self.ui.Feedback.setText("Enter an ID")
                return
            if not candidate:
                self.ui.Feedback.setText("Choose a Candidate")
                return
            if self.model.check_id(user_id):
                self.ui.Feedback.setText("ID already in use")
                return
            self.model.log_vote(user_id, candidate)
            self.ui.Feedback.setText(f"Voted for {candidate}")
            self.reset_ui()

        except ValueError:
            self.ui.Feedback.setText("Enter valid ID")



