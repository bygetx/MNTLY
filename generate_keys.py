import pickle
import streamlit_authenticator as stauth
from pathlib import Path


passwords = ["mntly123"]

hashed_password = stauth.Hasher(passwords).generate()
print(hashed_password)



