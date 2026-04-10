import pandas as pd
import matplotlib.pyplot as plt
import os

# Setup: Load data and create output folder
if not os.path.exists('outputs'):
    os.makedirs('outputs')

df = pd.read_csv('data/trends_analysed.csv')

# --- Chart 1: Top 10 Stories by Score (Horizontal Bar Chart) ---
plt.figure(figsize=(10, 6))
# Top 10 scores based on scores
top_10 = df.nlargest(10, 'score').sort_values('score', ascending=True)
titles = [t[:47] + "..." if len(t) > 50 else t for t in top_10['title']]
plt.barh(titles, top_10['score'], color='skyblue')
plt.xlabel('Score')
plt.title('Top 10 Stories by Score')
plt.tight_layout()
plt.savefig('outputs/chart1_top_stories.png')
plt.close()

# --- Chart 2: Stories per Category (Bar Chart) ---
plt.figure(figsize=(8, 6))
cat_counts = df['category'].value_counts()
colors = ['gold', 'lightgreen', 'coral', 'lightskyblue', 'orchid']

cat_counts.plot(kind='bar', color=colors[:len(cat_counts)])
plt.title('Number of Stories per Category')
plt.xlabel('Category')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('outputs/chart2_categories.png')
plt.close()

# --- Chart 3: Score vs Comments (Scatter Plot) ---
plt.figure(figsize=(8, 6))
popular = df[df['is_popular'] == True]
not_popular = df[df['is_popular'] == False]

plt.scatter(not_popular['score'], not_popular['num_comments'], alpha=0.5, label='Not Popular', c='blue')
plt.scatter(popular['score'], popular['num_comments'], alpha=0.5, label='Popular', c='red')

plt.title('Score vs Comments')
plt.xlabel('Score')
plt.ylabel('Number of Comments')
plt.legend()
plt.tight_layout()
plt.savefig('outputs/chart3_scatter.png')
plt.close()

# --- Bonus: Dashboard (Combined Figure) ---
# 2 rows, 2 columns dashboard
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle('TrendPulse Dashboard', fontsize=20)

# Dashboard - Plot 1 (Top Stories)
axes[0, 0].barh(titles, top_10['score'], color='skyblue')
axes[0, 0].set_title('Top 10 Stories by Score')

# Dashboard - Plot 2 (Categories)
cat_counts.plot(kind='bar', color=colors[:len(cat_counts)], ax=axes[0, 1])
axes[0, 1].set_title('Stories per Category')

# Dashboard - Plot 3 (Scatter Plot)
axes[1, 0].scatter(not_popular['score'], not_popular['num_comments'], alpha=0.5, c='blue', label='Not Popular')
axes[1, 0].scatter(popular['score'], popular['num_comments'], alpha=0.5, c='red', label='Popular')
axes[1, 0].set_title('Score vs Comments')
axes[1, 0].legend()
axes[1, 1].axis('off') 
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('outputs/dashboard.png')
print("Dashboard and all charts saved in 'outputs/' folder.")