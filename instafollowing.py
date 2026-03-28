followers = open("followers.txt", encoding="utf-8")
following = open("pplwhoifollow.txt", encoding="utf-8")
over = False
i=0
for i in range(1,918):
    over = False
    for j in range(1,878):
        if followers.readline(i) == following.readline(j):
            over = True
    if over == False:
        print(followers.readline(i))
