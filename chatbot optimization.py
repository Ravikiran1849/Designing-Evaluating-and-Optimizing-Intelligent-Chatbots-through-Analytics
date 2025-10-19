import csv
import random
from datetime import datetime, timedelta

# --- Configuration ---
FILENAME = "interaction_logs.csv"
NUMBER_OF_ROWS = 200
USER_IDS = [f"user_{i}" for i in range(1, 21)] # 20 unique users
INTENTS = [
    'check_balance', 'make_transfer', 'check_transaction_history', 
    'report_lost_card', 'ask_faq_interest_rates', 'ask_for_human'
]
# Make some intents more common than others to simulate real data
INTENT_WEIGHTS = [0.4, 0.3, 0.15, 0.05, 0.05, 0.05]

# --- Data Generation ---
header = ['user_id', 'timestamp', 'intent']
data = []

# Set a start time for the logs
current_time = datetime.now() - timedelta(days=30)

for _ in range(NUMBER_OF_ROWS):
    # Choose a random user
    user_id = random.choice(USER_IDS)
    
    # Choose a weighted random intent
    intent = random.choices(INTENTS, weights=INTENT_WEIGHTS, k=1)[0]
    
    # Increment the timestamp randomly to make it sequential but not uniform
    current_time += timedelta(minutes=random.randint(5, 120))
    timestamp = current_time.strftime('%Y-%m-%d %H:%M:%S')
    
    # Add the row to our data list
    data.append([user_id, timestamp, intent])

# --- Writing to CSV File ---
try:
    with open(FILENAME, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        # Write the header
        writer.writerow(header)
        
        # Write the data rows
        writer.writerows(data)
        
    print(f"Successfully created '{FILENAME}' with {len(data)} rows of data.")

except IOError as e:
    print(f"Error writing to file: {e}")