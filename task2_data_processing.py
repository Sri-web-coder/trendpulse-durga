import pandas as pd

# --- Task 1: Load the JSON File ---
# Assuming the file name matches the one in your 'Expected Output' image
file_path = 'data/trends_20260408.json'
df = pd.read_json(file_path)

print(f"Loaded {len(df)} stories from {file_path}")

# --- Task 2: Clean the Data ---

# 1. Duplicates: remove rows with the same post_id
df = df.drop_duplicates(subset=['post_id'])
print(f"After removing duplicates: {len(df)}")

# 2. Missing values: drop rows where post_id, title, or score is missing
df = df.dropna(subset=['post_id', 'title', 'score'])
print(f"After removing nulls: {len(df)}")

# 3. Data types: make sure score and num_comments are integers
# We use errors='coerce' just in case there are non-numeric strings
df['score'] = pd.to_numeric(df['score'], errors='coerce').fillna(0).astype(int)
df['num_comments'] = pd.to_numeric(df['num_comments'], errors='coerce').fillna(0).astype(int)

# 4. Low quality: remove stories where score is less than 5
df = df[df['score'] >= 5]
print(f"After removing low scores: {len(df)}")

# 5. Whitespace: strip extra spaces from the title column
df['title'] = df['title'].str.strip()

print(f"Total rows remaining after cleaning: {len(df)}")

# --- Task 3: Save as CSV ---

output_path = 'data/trends_clean.csv'
df.to_csv(output_path, index=False)

print(f"\nSaved {len(df)} rows to {output_path}")

# Quick summary: how many stories per category
print("\nStories per category:")
print(df['category'].value_counts())