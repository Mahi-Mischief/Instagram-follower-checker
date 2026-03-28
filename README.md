# Instagram Follower Checker (`insta-follower-check`)

A simple Python utility to compare your "Following" list against your "Followers" list on Instagram. This script helps you identify which accounts you follow but are not following you back.

---

## How it Works

This program uses data that you provide (copied from the Instagram web application) to perform a local comparison. It does not use the Instagram API or require your login credentials, making it a safe alternative.

The project consists of three key files:
1.  **`chat.py`**: The primary Python script that performs the user comparison.
2.  **`followers.txt`**: A data file for your current list of followers.
3.  **`pplwhoifollow.txt`**: A data file for the list of accounts you are currently following.

---

## How to Use the Program

### Step 1: Prepare Your Data

You must gather your follower and following data manually from the Instagram website. This is the safest way to provide data to the tool.

#### A. Collect Your Followers
1.  Go to `https://www.instagram.com` and log in.
2.  Navigate to **your profile page**.
3.  Click on the **"Followers"** link (the number, e.g., "500 Followers") to open the list.
4.  Scroll to the very bottom of the list to ensure all accounts are loaded.
5.  Highlight (Select All, `Ctrl+A`) the entire list from top to bottom.
6.  Open the `followers.txt` file in this repository.
7.  Paste (`Ctrl+V`) the list you just copied into this file. Make sure each user is on a new line.

#### B. Collect The People You Follow
1.  On your Instagram profile page, click the **"Following"** link (the number, e.g., "400 Following") to open the list.
2.  Repeat the process: Scroll to the bottom of the list, highlight all names (`Ctrl+A`), and copy (`Ctrl+C`).
3.  Open the `pplwhoifollow.txt` file in this repository.
4.  Paste (`Ctrl+V`) the list you just copied into this file.

### Step 2: Run the Program

Now that your data files are populated, you can run the comparison script.

1.  Open your command line or terminal (e.g., PyCharm Terminal).
2.  Navigate to the project folder (`C:\Users\deshp\PycharmProjects\insta`).
3.  Execute the script using Python:

```bash
python chat.py
