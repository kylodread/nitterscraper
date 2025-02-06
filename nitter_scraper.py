import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
import tkinter as tk
from tkinter import ttk, messagebox

def scrape_tweets():
    username = username_entry.get().strip()
    if not username:
        messagebox.showerror("Error", "Please enter a username")
        return

    # Remove @ symbol if user included it
    username = username.lstrip('@')
    
    status_text.set("Scraping tweets...")
    root.update()

    try:
        NITTER_INSTANCE = "https://nitter.net"
        url = f"{NITTER_INSTANCE}/{username}"

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "DNT": "1"
        }
        
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            tweets = soup.find_all("div", class_="tweet-content")
            
            if tweets:
                filename = f"{username}_tweets.txt"
                with open(filename, 'w', encoding='utf-8') as f:
                    for i, tweet in enumerate(tweets, 1):
                        f.write(f"Tweet {i}:\n")
                        f.write("=" * 50 + "\n")
                        f.write(tweet.text.strip() + "\n")
                        f.write("=" * 50 + "\n\n")
                
                status_text.set(f"Success! Found {len(tweets)} tweets. Saved to {filename}")
                messagebox.showinfo("Success", f"Found {len(tweets)} tweets.\nSaved to {filename}")
            else:
                status_text.set("No tweets found")
                messagebox.showwarning("Warning", "No tweets found")
        else:
            status_text.set(f"Error: Status code {response.status_code}")
            messagebox.showerror("Error", f"Failed to access {NITTER_INSTANCE}\nStatus code: {response.status_code}")
    
    except Exception as e:
        status_text.set(f"Error: {str(e)}")
        messagebox.showerror("Error", f"An error occurred:\n{str(e)}")

# Create the main window
root = tk.Tk()
root.title("Twitter Scraper")
root.geometry("400x200")

# Create and pack widgets
frame = ttk.Frame(root, padding="10")
frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(frame, text="Enter Twitter Username:").pack(pady=5)

username_entry = ttk.Entry(frame, width=40)
username_entry.pack(pady=5)

ttk.Button(frame, text="Scrape Tweets", command=scrape_tweets).pack(pady=10)

status_text = tk.StringVar()
status_text.set("Ready")
status_label = ttk.Label(frame, textvariable=status_text, wraplength=350)
status_label.pack(pady=5)

# Start the GUI
root.mainloop()