import pickle
import os

class DataManager:
    SAVE_FILE = "university_state.pkl"

    @staticmethod
    def save_data(data):
        try:
            with open(DataManager.SAVE_FILE, "wb") as f:
                pickle.dump(data, f)
        except Exception:
            pass

    @staticmethod
    def load_data():
        if os.path.exists(DataManager.SAVE_FILE):
            try:
                with open(DataManager.SAVE_FILE, "rb") as f:
                    return pickle.load(f)
            except Exception:
                return []
        return []