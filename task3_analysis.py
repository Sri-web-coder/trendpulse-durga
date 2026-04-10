import pandas as pd
import numpy as np

# Loading trends_clean.csv
df = pd.read_csv('data/trends_clean.csv')

print(f"Loaded data: {df.shape}")
print("\nFirst 5 rows:")
print(df.head())

# Calculating averages
avg_score = df['score'].mean()
avg_comments = df['num_comments'].mean()
print(f"\nAverage score : {avg_score:.2f}")
print(f"Average comments: {avg_comments:.2f}")

# Basic Analysis with NumPy
print("\n--- NumPy Stats ---")
scores = df['score'].values 

print(f"Mean score : {np.mean(scores):.2f}")
print(f"Median score : {np.median(scores):.2f}")
print(f"Std deviation : {np.std(scores):.2f}")
print(f"Max score : {np.max(scores)}")
print(f"Min score : {np.min(scores)}")

# Category with most stories
most_common_cat = df['category'].value_counts().idxmax()
cat_count = df['category'].value_counts().max()
print(f"\nMost stories in: {most_common_cat} ({cat_count} stories)")

# Stories with most comments
most_commented_idx = df['num_comments'].idxmax()
most_commented_story = df.loc[most_commented_idx]
print(f"Most commented story: '{most_commented_story['title']}' - {most_commented_story['num_comments']} comments")

#  Add New Columns
# Formula 1: engagement = num_comments / (score + 1)
df['engagement'] = df['num_comments'] / (df['score'] + 1)

# Formula 2: is_popular = True if score > average score, else False
df['is_popular'] = df['score'] > avg_score

#  Save the Result
output_file = 'data/trends_analysed.csv'
df.to_csv(output_file, index=False)
print(f"\nSaved to {output_file}")
