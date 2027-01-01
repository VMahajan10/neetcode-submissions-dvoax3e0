class Twitter:

    def __init__(self):
        self.followMap = defaultdict(set)
        self.tweetList = defaultdict(list)
        self.timer = 0 
        

    #have a userId list that basically stores all of the tweetIds 
    #defaultdict(list) --> track each user list for each individualized tweetId
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetList[userId].append((tweetId, self.timer))
        self.timer -= 1 
        
    #Order the arrival of the tweets by a certain time. We need to sort so we can get the lastest tweets. Constant time variable, append the time with the tweet that user posts --> goes back to postTweet function. More negative the time --> more recent the time is in a minHeap 
    def getNewsFeed(self, userId: int) -> List[int]:
        minHeap = []
        self.followMap[userId].add(userId)

        for user in self.followMap[userId]:
            if user in self.tweetList:
                count = len(self.tweetList[user]) - 1 
                tId, time = self.tweetList[user][count]
                heapq.heappush(minHeap, (time, tId, user, count))

        res = []
        while len(res) < 10 and minHeap:
            time, tweetId, user, count = heapq.heappop(minHeap)
            res.append(tweetId)
            if count - 1 >= 0:
                newId, theTime = self.tweetList[user][count - 1]
                heapq.heappush(minHeap, (theTime, newId, user, count-1))

        return res


    #Use a tailored hashset that track whether a user follows a specific followeee
    #Follow --> append followee to follower set 
    #unfollow --> first check to see if followee in follower set then we remove the followee from the follower set. Use a defaultdict(set) --> Map a set to each individual follower 
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)

        
