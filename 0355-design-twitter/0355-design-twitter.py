import heapq
class Twitter:
    def __init__(self):
        self.tweets = {}
        self.following = {}
        self.time = 0
    def postTweet(self, userId, tweetId):
        self.time += 1
        if userId not in self.tweets:
            self.tweets[userId] = []
        self.tweets[userId].append((self.time, tweetId))
    def getNewsFeed(self, userId):
        heap = []
        users = self.following.get(userId, set()) | {userId}
        for user in users:
            if user in self.tweets:
                i = len(self.tweets[user]) - 1
                t, tweet = self.tweets[user][i]
                heapq.heappush(heap, (-t, tweet, user, i))
        result = []
        while heap and len(result) < 10:
            t, tweet, user, i = heapq.heappop(heap)
            result.append(tweet)
            if i > 0:
                i -= 1
                t, tweet = self.tweets[user][i]
                heapq.heappush(heap, (-t, tweet, user, i))
        return result
    def follow(self, followerId, followeeId):
        if followerId != followeeId:
            self.following.setdefault(followerId, set()).add(followeeId)
    def unfollow(self, followerId, followeeId):
        self.following.get(followerId, set()).discard(followeeId)