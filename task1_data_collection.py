import requests
import json
import os
import time 
from datetime import datetime
KEYWORDS = {
    "technology": ["AI", "Machine Learning", "Data Science", "Python", "Cloud", "Programming", "Tech", "Innovation", "Software", "Development"],
    "sports": ["Cricket", "Football", "Basketball", "Tennis", "Hockey", "Olympics", "Championship", "League", "Match", "Score"],
    "science": ["Science", "Research", "Discovery", "Space", "Biology", "Physics", "Chemistry", "Astronomy", "Study", "Experiment"],
    "finance": ["Finance", "Economy", "Market", "Stocks", "Investment", "Business", "Trade", "Analysis", "Economic", "Financial"],
    "gaming": ["Gaming", "Games", "Play", "Gamer", "Esports", "Console", "Mobile", "PC", "Stream", "Virtual"]
}

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"
HEADERS = {
    "User-Agent":"TrendPulse/1.0"
}
def categorize_tales(title):
    title = title.lower()
    for category, keywords in KEYWORDS.items():
        for keyword in keywords:
            if keyword.lower() in title:
                return category
    return "other"
def collecting_data():
    collected_stories = []
    category_counts = {cat: 0 for cat in KEYWORDS.keys()}
    category_counts["other"] = 0
    MAX_PER_CATEGORY = 30
    MAX_TOTAL = 125

    try:
        # Fetch top stories IDs
        response = requests.get(TOP_STORIES_URL, headers=HEADERS)
        top_story_ids = response.json()[:2000] 

        print(f"Fetched {len(top_story_ids)} top story IDs. Starting details collection...")

        for story_id in top_story_ids:
            if len(collected_stories) >= MAX_TOTAL:
                break

            # Check if category limit reached for all
            if all(count >= MAX_PER_CATEGORY for count in category_counts.values()):
                break

            try:
                # Fetch individual story details
                story_response = requests.get(ITEM_URL.format(story_id), headers=HEADERS)
                story_data = story_response.json()

                if story_data and 'title' in story_data:
                    category = categorize_tales(story_data['title'])

                    if  category_counts[category] < MAX_PER_CATEGORY:
                        # Extract required fields
                        cleaned_story = {
                            "post_id": story_data.get("id"),
                            "title": story_data.get("title"),
                            "category": category,
                            "score": story_data.get("score"),
                            "num_comments": story_data.get("descendants", 0),
                            "author": story_data.get("by"),
                            "collected_at": datetime.now().isoformat()
                        }
                        collected_stories.append(cleaned_story)
                        category_counts[category] += 1
                        print(f"Collected: {story_data.get('title')} [{category}] ({len(collected_stories)}/{MAX_TOTAL})")
                
                # Apply throttling as required by the policy (wait after category loop, but here we add a small delay to avoid hammering API)
                time.sleep(2) 

            except requests.RequestException as e:
                print(f"Error fetching story {story_id}: {e}")
                continue
        
        print("Data collection finished.")
        return collected_stories

    except requests.RequestException as e:
        print(f"Error fetching top stories: {e}")
        return []

# Save the data (add this to the end of your script)
if __name__ == "__main__":
    output_dir = "data"
    os.makedirs(output_dir, exist_ok=True)
    
    print("Starting data collection...")
    stories = collecting_data()

    if stories:
        timestamp = datetime.now().strftime("%Y%m%d")
        file_path = os.path.join(output_dir, f"trends_{timestamp}.json")
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(stories, f, ensure_ascii=False, indent=4)
        print(f"Successfully saved {len(stories)} stories to {file_path}")
    else:
        print("No stories collected.")
