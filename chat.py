with open("followers.txt", encoding="utf-8") as followers, open("pplwhoifollow.txt", encoding="utf-8") as following:
    followers_set = set(line.strip() for line in followers)  # Convert followers to a set
    following_set = set(line.strip() for line in following)  # Convert following to a set
not_following_back = following_set - followers_set
for i in not_following_back:
    print(i)