class Twitter:

    def __init__(self):
        self.time = 0 
        self.tweetMap = {}
        self.followMap = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap.setdefault(userId, []).append((self.time, tweetId))
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []

        users = self.followMap.get(userId, set()) | {userId}

        for user in users:
            if user in self.tweetMap:
                index = len(self.tweetMap[user]) - 1
                time, tweetId = self.tweetMap[user][index]

                heapq.heappush(
                    minHeap,
                    [time, tweetId, user, index - 1]
                )

        while minHeap and len(res) < 10:
            time, tweetId, user, index = heapq.heappop(minHeap)
            res.append(tweetId)

            if index >= 0:
                time, tweetId = self.tweetMap[user][index]

                heapq.heappush(
                    minHeap,
                    [time, tweetId, user, index - 1]
                )

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId) 
