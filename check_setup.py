# Import every library we need for MsgSecure
import flask
import sklearn
import pandas
import numpy
import nltk
import joblib

# Download the NLTK stopwords list (common words like "the", "is")
nltk.download('stopwords')

# Print the version of each library to confirm it is installed
print("Flask version:", flask.__version__)
print("scikit-learn version:", sklearn.__version__)
print("pandas version:", pandas.__version__)
print("numpy version:", numpy.__version__)
print("nltk version:", nltk.__version__)
print("joblib version:", joblib.__version__)

# Final message if nothing crashed
print("All libraries are installed. MsgSecure setup is ready!")

# to check the set up of the libraries needed for MsgSecure run the following command in your terminal: python check_setup.py