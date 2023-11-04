import pickle
import streamlit_authenticator as stauth
from pathlib import Path


passwords = ["abc123" , "def456" , "tastebuty"]

hashed_password = stauth.Hasher(passwords).generate()
print(hashed_password)



