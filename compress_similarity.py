import pickle
import joblib

# Step 1: Load the original similarity matrix
similarity_df = pickle.load(open("similarity.pkl", "rb"))

# Step 2: Save it in compressed format
joblib.dump(similarity_df, "similarity_compressed.pkl", compress=3)

print("Compressed similarity matrix saved successfully.")
